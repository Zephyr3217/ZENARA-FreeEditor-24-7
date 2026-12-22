import {verifyFolder, limit, current} from './zenara-check.mjs?v=1.2.2';

const el = id => document.getElementById(id);
const picker = el('files'), button = el('choose');
function state(mode, title, guide, message = '') {
  el('check').dataset.state = mode;
  el('title').textContent = title;
  el('guide').textContent = guide;
  el('status').textContent = message;
  el('fresh').hidden = mode !== 'problem' && mode !== 'old';
  button.disabled = mode === 'busy';
  button.querySelector('span').textContent = mode === 'busy' ? 'Checking…' : 'Choose another folder';
}
el('label').textContent = 'Official release  ·  v' + current;
if ('webkitdirectory' in picker && window.isSecureContext && window.crypto?.subtle) {
  button.disabled = false;
} else {
  state('problem', 'Folder check unavailable', 'Open the official HTTPS page in a recent desktop browser or use the standalone checker below.');
  button.hidden = true;
  el('launch').open = true;
}
button.addEventListener('click', () => picker.click());
picker.addEventListener('change', async () => {
  if (!picker.files.length) return;
  const problems = el('issues');
  problems.hidden = true;
  problems.replaceChildren();
  state('busy', 'Checking your files', 'Reading the selected folder on this device.');
  try {
    if (picker.files.length > 2000) throw Error('Choose just the extracted FreeEditor folder.');
    const files = new Map();
    let top;
    for (const file of picker.files) {
      const [parent, ...parts] = file.webkitRelativePath.split('/');
      const path = parts.join('/');
      top ??= parent;
      if (top !== parent || !path || files.has(path)) throw Error('Choose one extracted FreeEditor folder.');
      files.set(path, file);
    }
    const result = await verifyFolder(files.keys(), async name => {
      const file = files.get(name);
      if (file.size > limit) throw Error('Unexpected size for a release file.');
      return file.arrayBuffer();
    }, (i, total) => { if (i % 10 === 0) el('status').textContent = i + ' of ' + total; });
    const summary = result.checked + ' files · v' + result.version + (result.config ? ' · Local settings excluded' : '');
    if (result.ok) {
      if (result.current) {
        state('match', 'Release files match', 'Open this folder in your assistant and type “Prepare set-up”. Stay online for the first launch.', summary);
      } else {
        state('old', 'Earlier release matches', 'Your files match an older release. Get the latest release for the current setup options.', summary);
      }
    } else {
      state('problem', 'Check failed', 'Stop here. Extract a fresh official ZIP into a new folder, then check again. Keep your own projects separate.');
      let count = 0;
      for (const [key, label] of [['changed','Changed or unreadable'],['missing','Missing'],['unexpected','Extra']]) {
        for (const path of result[key]) {
          if (++count > 8) continue;
          const item = document.createElement('li');
          item.textContent = label + ' · ' + path;
          problems.append(item);
        }
      }
      el('status').textContent = count + (count === 1 ? ' file needs attention' : ' files need attention') + (count > 8 ? ' · First 8 shown' : '');
      problems.hidden = false;
    }
  } catch (error) {
    state('problem', 'Couldn’t verify this folder', error instanceof DOMException ? 'A file was unreadable. Try a clean extraction.' : error.message);
  } finally {
    picker.value = '';
    button.disabled = false;
  }
});
