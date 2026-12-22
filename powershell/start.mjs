const code = document.querySelector('#command');
const button = document.querySelector('#copy');
const status = document.querySelector('#status');
const modes = document.querySelector('fieldset');
const original = code.textContent;
function changeMode() {
  const guided = modes.querySelector('input:checked').value === '--start';
  code.textContent = guided ? original : original.replace('node.exe $file --start', 'node.exe $file --setup');
  document.querySelector('#chat').hidden = !guided;
  document.querySelector('#terminal').hidden = guided;
  status.textContent = '';
}
modes.addEventListener('change', changeMode);
window.addEventListener('pageshow', changeMode);
button.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(code.textContent);
    status.textContent = 'Copied. Paste into PowerShell and press Enter.';
  } catch {
    const selection = window.getSelection();
    selection.selectAllChildren(code);
    status.textContent = 'Block selected. Press Ctrl+C to copy it.';
  }
});
modes.hidden = button.hidden = false;
changeMode();
