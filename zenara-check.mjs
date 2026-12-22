// ZENARA FreeEditor external verifier. This file is published separately from the kit.
// Keep it in a trusted folder. This module has no third-party dependencies.
const releases = new Map([
  ['6396d6b448d3d4863a310be468774f3a4801ee5cbee7493381577ac555513d9e', '1.2.1'],
  ['ec4b263a06761f85c1754a26601810218edb82c74fc40e793e1cc7dde3ee56c9', '1.1.1'],
  ['1d3eba5971ef50201201a4459b37f7987a6a3d322bcf2f644a549ecd37db4bdc', '1.1.0'],
  ['3a7f571db26162c40d9aa43e1eab7ffa98d8e855c43ef3c96c53fc0a23e470d6', '1.0.1'],
  ['acf0852a44cf9f6a1534f1d3f805ec9918bb8431a8e540371c7f6f555905d507', '1.0.0']
]);
export const current = releases.values().next().value;
export const limit = 1024 * 1024;
const skip = new Set(['.DS_Store', 'Thumbs.db', 'desktop.ini']);
const settings = 'editor.local.json';
export function excluded(path) {
  return path.startsWith('.git/') || skip.has(path.split('/').pop());
}
async function digest(bytes) {
  const sum = await globalThis.crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(sum), n => n.toString(16).padStart(2, '0')).join('');
}
export async function verifyFolder(names, read, report = () => {}) {
  if (!globalThis.crypto?.subtle) throw Error('Open the official HTTPS page or use Node.js 22.12 or later.');
  const all = new Set(names);
  if (!all.has('RELEASE.json')) throw Error('No RELEASE.json found. Choose the extracted folder that contains editor.mjs.');
  const data = await read('RELEASE.json');
  if (data.byteLength > limit) throw Error('The release information is too large.');
  // No filenames, keys, or hashes from the folder are trusted until this succeeds.
  const version = releases.get(await digest(data));
  if (!version) throw Error('Unknown or changed RELEASE.json. Check for a newer verifier or extract a fresh official ZIP.');
  const {manifest} = JSON.parse(new TextDecoder('utf-8', {fatal: true}).decode(data));
  if (manifest.version !== version || !manifest.files['integrity.mjs']) throw Error('Release information is incomplete.');
  const files = Object.entries(manifest.files);
  const missing = [], changed = [], unexpected = [];
  const expected = new Set(['RELEASE.json', ...Object.keys(manifest.files)]);
  const config = all.has(settings);
  for (const path of all) {
    if (path !== settings && !excluded(path) && !expected.has(path)) unexpected.push(path);
  }
  let checked = 1;
  for (const [path, expectedHash] of files) {
    if (!all.has(path)) missing.push(path);
    else {
      try {
        const bytes = await read(path);
        if (bytes.byteLength > limit || await digest(bytes) !== expectedHash) changed.push(path);
      } catch { changed.push(path); }
    }
    report(++checked, expected.size);
  }
  return {version, current: version === current, checked, missing, changed, unexpected, config,
    ok: !missing.length && !changed.length && !unexpected.length};
}

async function main(args) {
  const fs = await import('node:fs/promises');
  const path = await import('node:path');
  const {fileURLToPath} = await import('node:url');
  const {spawnSync} = await import('node:child_process');
  const [folder, flag, command, ...rest] = args;
  if (!folder || (args.length > 1 && (flag !== '--run' || !command))) {
    throw Error('Usage: node zenara-check.mjs "PATH_TO_EDITOR" [--run editor.mjs coach]');
  }
  const root = await fs.realpath(folder);
  const self = await fs.realpath(fileURLToPath(import.meta.url));
  const rel = path.relative(root, self);
  if (!path.isAbsolute(rel) && !rel.startsWith('..' + path.sep)) {
    throw Error('Use a trusted copy of zenara-check.mjs stored outside the editor folder.');
  }
  const names = [];
  async function visit(dir, prefix = '') {
    for (const item of await fs.readdir(dir, {withFileTypes: true})) {
      const key = prefix + item.name;
      if (key === '.git' && item.isDirectory()) continue;
      if (item.isSymbolicLink()) throw Error('A symbolic link was found. Check a clean extraction.');
      if (item.isDirectory()) {
        if (key.split('/').length > 16) throw Error('Too many nested folders. Select the extracted editor.');
        await visit(path.join(dir, item.name), key + '/');
      } else {
        if (!item.isFile()) throw Error('Unexpected file type. Check a clean extraction.');
        if (!excluded(key)) names.push(key);
        if (names.length > 2000) throw Error('Too many files. Select just the extracted editor.');
      }
    }
  }
  await visit(root);
  const r = await verifyFolder(names, async key => {
    const file = path.join(root, key);
    const info = await fs.lstat(file);
    if (!info.isFile() || info.size > limit) throw Error('Unexpected file.');
    return fs.readFile(file);
  });
  if (!r.ok) {
    const messages = [];
    for (const group of ['missing', 'changed', 'unexpected']) {
      for (const name of r[group].slice(0, 8)) messages.push(group + ' ' + JSON.stringify(name));
    }
    throw Error('Check failed. No editor command ran.\n' + messages.join('\n'));
  }
  console.log('ZENARA FreeEditor ' + r.version + ' · ' + r.checked + ' release files match.');
  if (r.config) console.log('Local settings are outside the check.');
  if (!r.current) console.log('Earlier release. Get the current kit before using verified launch.');
  if (!command) return;
  if (!r.current) throw Error('Verified launch requires the current release.');
  const allowed = ['editor.mjs','check.mjs','compose.mjs','mode-b.mjs','mode-c.mjs',
    'orchestra.mjs','preview.mjs','production.mjs','voices.mjs'];
  if (!allowed.includes(command)) throw Error('Choose a supported FreeEditor command.');
  const child = spawnSync(process.execPath, [path.join(root, command), ...rest], {
    cwd: root, shell: false, stdio: 'inherit',
    env: {...process.env, HYPERFRAMES_NO_TELEMETRY:'1', DO_NOT_TRACK:'1',
      HYPERFRAMES_NO_UPDATE_CHECK:'1', HYPERFRAMES_NO_AUTO_INSTALL:'1'}
  });
  if (child.error) throw Error('Could not start the editor.');
  process.exitCode = child.status ?? 1;
}
if (typeof process !== 'undefined' && process.versions?.node) {
  const {pathToFileURL} = await import('node:url');
  if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
    try { await main(process.argv.slice(2)); }
    catch (error) {
      console.error('ZENARA · ' + (error.code ? 'Cannot read the selected folder or file.' : error.message));
      process.exitCode = 2;
    }
  }
}
