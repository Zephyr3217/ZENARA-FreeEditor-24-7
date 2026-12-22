// ZENARA FreeEditor external verifier. This file is published separately from the kit.
// Keep it in a trusted folder. This module has no third-party dependencies.
const releases = new Map([
  ['76b0af322eaa8376c1fcd5c67b4f391b6ed46fe3b35c118618ad418c16296c4c', '1.2.2'],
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
  const {homedir} = await import('node:os');
  const guided = args[0] === '--start';
  const managed = guided || args[0] === '--setup';
  const external = new Set(['.tools', 'node_modules', 'audit-sources', '.cache']);
  const env = {...process.env, HYPERFRAMES_NO_TELEMETRY:'1', DO_NOT_TRACK:'1',
    HYPERFRAMES_NO_UPDATE_CHECK:'1', HYPERFRAMES_NO_AUTO_INSTALL:'1'};
  let fresh = false;
  if (managed) {
    if (args.length !== 1) throw Error('Use --start or --setup on its own.');
    const [major, minor] = process.versions.node.split('.').map(Number);
    if (major < 22 || (major === 22 && minor < 12)) throw Error('Install Node.js 22.12 or newer, then reopen PowerShell.');
    const parent = path.join(homedir(), 'ZENARA');
    const target = path.join(parent, 'FreeEditor-' + current);
    await fs.mkdir(parent, {recursive:true});
    if (!(await fs.lstat(parent)).isDirectory()) throw Error('Choose a normal ZENARA home folder without links.');
    const info = await fs.lstat(target).catch(e => { if (e.code !== 'ENOENT') throw e; });
    if (info && !info.isDirectory()) throw Error('The target is a link or a file. Nothing was replaced.');
    if (!info) {
      const repo = 'https://github.com/Zephyr3217/ZENARA-FreeEditor-24-7.git';
      console.log('Getting FreeEditor ' + current + ' from the official GitHub repository…');
      const git = spawnSync('git', ['-c','core.autocrlf=false','clone','--depth=1','--single-branch',
        '--branch=main','--no-tags','--',repo,target],
        {cwd:parent, shell:false, stdio:'inherit', timeout:120000, env:{...env, GIT_TERMINAL_PROMPT:'0'}});
      if (git.error?.code === 'ENOENT') throw Error('Install Git from https://git-scm.com/downloads/win and reopen PowerShell.');
      if (git.error || git.status !== 0) throw Error('Git could not finish the download. Check your connection and retry. Keep any existing files.');
      fresh = true;
    }
    args = [target,'--run','editor.mjs',guided ? 'coach' : 'setup'];
  }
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
        if (managed && !fresh && (external.has(key) || item.name === '__pycache__')) continue;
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
  if (fresh && r.config) throw Error('Unexpected local settings in the download. No editor command ran.');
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
  if (managed) {
    console.log('Project folder: ' + root);
    if (!fresh) console.log('Installed tools and local settings are outside the release check.');
  }
  const child = spawnSync(process.execPath, [path.join(root, command), ...rest], {
    cwd: root, shell: false, stdio: guided ? ['ignore','pipe','inherit'] : 'inherit',
    encoding: 'utf8', env
  });
  if (guided && child.status === 0) {
    const {setup} = JSON.parse(child.stdout);
    const pending = setup.checks.filter(check => check.status !== 'ready').map(check => check.name);
    console.log(setup.ready ? 'Setup ready.' : pending.length ? 'Check next: ' + pending.join(', ') + '.' : 'Finish saving your local settings.');
    console.log('Open the project folder above in your assistant and type “Prepare set-up”.');
    console.log('To continue in PowerShell, choose Terminal setup on the official quick start page.');
  }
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
