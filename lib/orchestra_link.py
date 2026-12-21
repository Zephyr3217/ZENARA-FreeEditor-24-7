"""Load the bundled Orchestra engine by verified bytes and bind private state to the media library."""
from hashlib import sha256
import importlib.util
from importlib.machinery import SourceFileLoader
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
MODULES = ('bridge', 'routing', 'resources', 'workflow', 'orchestra', 'contracts', 'workforce')


class Hold(Exception):
    pass


def check(ok, reason):
    if not ok:
        raise Hold(reason)


class PinnedSource(SourceFileLoader):
    def get_code(self, fullname):
        # Read verified source directly, never bytecode left in a worker installation.
        return self.source_to_code(self.source, self.path)


def connect(config):
    root = HERE.parent / 'orchestra'
    check(root.is_absolute() and not root.drive.startswith('\\') and root.is_dir()
          and root.resolve() == root, 'orchestra_unavailable')
    required = {n+'.py' for n in MODULES} | {'profiles.json', 'models.json', 'policy.json', 'production-profiles.json'}
    check(set(config['pins']) == required, 'incomplete_pins')
    sources = {}
    for file, digest in config['pins'].items():
        p = root / file
        check(p.is_file() and p.resolve() == p, 'installation_mismatch')
        sources[file] = p.read_bytes()
        check(sha256(sources[file]).hexdigest() == digest,
              'installation_mismatch')
    # Isolated interpreter, fixed module names and verified source, no plugin search path.
    for name in MODULES:
        path = root / (name+'.py')
        loader = PinnedSource(name, str(path))
        loader.source = sources[path.name]
        spec = importlib.util.spec_from_file_location(name, path, loader=loader)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    import orchestra as scheduler
    check(scheduler.VERSION == config['version'] == '1.2.0', 'version_mismatch')
    return scheduler


def worker_path():
    value = os.getenv("FREEEDITOR_WORKER", "")
    if not value:
        return None
    path = Path(value)
    if (not path.is_absolute() or path.drive.startswith('\\') or value.startswith('//')
            or not path.is_file() or path.resolve()!=path or not os.access(path, os.X_OK)):
        return None
    if os.name == 'nt' and path.suffix.lower() != '.exe':
        return None
    return path


def main():
    check(sys.version_info >= (3,12), 'python_3_12_required')
    o = connect(json.loads((HERE/'orchestra.json').read_text('utf-8')))
    raw = sys.stdin.buffer.read(32001)
    check(len(raw)<=32000, 'oversize_input')
    data = o.bridge.decode(raw)
    worker = worker_path()
    if data.get('action')=='doctor':
        return dict(status='ready',version=o.VERSION,python='.'.join(map(str,sys.version_info[:3])),
                    workerConfigured=worker is not None,workerRequested=bool(os.getenv('FREEEDITOR_WORKER')),
                    contracts=sorted(sys.modules['contracts'].SPECS),newAttempts=0)
    check(data.get('workforce') is True,'typed_task_required')
    root = Path(data.pop('mediaRoot'))
    check(root.is_absolute() and root.is_dir() and root.resolve()==root
          and not root.drive.startswith('\\') and not str(root).startswith('//'), 'invalid_media_root')
    state = root / 'orchestra'
    check(state.resolve()==state and not state.is_symlink() and not state.is_junction(),'redirected_state')
    state.mkdir(exist_ok=True)
    ledger = state / 'receipts'
    check(ledger.resolve()==ledger and not ledger.is_symlink() and not ledger.is_junction(),'redirected_receipts')
    data['ledger'] = str(ledger)
    o.ROOT = state
    o.bridge.configure(state, worker)
    import workforce
    try:
        return workforce.handle(o, data)
    except workforce.Pause as exc:
        raise Hold(str(exc)) from exc


if __name__ == '__main__':
    try:
        output = main()
    except Hold as exc:
        output = dict(status='fallback', reason=str(exc), newAttempts=0)
    except Exception:
        output = dict(status='fallback', reason='check_contract_lock_and_work_history')
    print(json.dumps(output, ensure_ascii=True))
