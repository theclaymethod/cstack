"""Materialize this fixture with current C Stack skills in a new local workspace."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from source_checkout import locate

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help="New directory outside the playground fixture")
    parser.add_argument('--source', type=Path, help='C Stack checkout overriding automatic discovery')
    args = parser.parse_args()
    source = locate(args.source, ROOT)
    if args.out.is_symlink():
        raise SystemExit(f'Refusing to create a workspace through a symlink: {args.out}')
    output = args.out.resolve()
    if output.exists() or output.is_symlink():
        raise SystemExit('Choose a new workspace directory; existing work is preserved')
    if output == ROOT or ROOT in output.parents:
        raise SystemExit('Create workspaces outside the canonical fixture directory')
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix='.playground-', dir=output.parent))
    try:
        staged = temporary / 'workspace'
        shutil.copytree(ROOT, staged, symlinks=True,
                        ignore=shutil.ignore_patterns('.git', '.agents', '.claude', '.cursor',
                                                     'cstack-skills.lock.json', '.cstack-source.json',
                                                     'eval-runs', '.venv', '__pycache__', '*.pyc', '.DS_Store'))
        (staged / '.cstack-source.json').write_text(json.dumps({'source': str(source)}, indent=2) + '\n')
        install = subprocess.run([sys.executable, str(staged / 'scripts/sync_skills.py'), '--source', str(source)],
                                 text=True, capture_output=True)
        if install.returncode:
            raise SystemExit(install.stderr or install.stdout)
        initialized = subprocess.run(['git', 'init', '-b', 'main'], cwd=staged, text=True, capture_output=True)
        if initialized.returncode:
            raise SystemExit(initialized.stderr)
        try:
            report = json.loads(install.stdout)
        except ValueError as error:
            raise SystemExit(f'Invalid JSON from sync_skills.py: {error}') from None
        skills = report.get('installed') if isinstance(report, dict) else None
        if not isinstance(skills, list) or not all(isinstance(name, str) for name in skills):
            raise SystemExit('Expected an installed skill list from sync_skills.py')
        if output.exists() or output.is_symlink():
            raise SystemExit('Workspace appeared during preparation; refusing overwrite')
        os.rename(staged, output)
    finally:
        shutil.rmtree(temporary)
    print(json.dumps({'workspace': str(output), 'source': str(source), 'skills': skills,
                      'git': 'local repository initialized; no remote or commit'}, indent=2))


if __name__ == '__main__':
    try:
        main()
    except OSError as error:
        raise SystemExit(f'Cannot create workspace: {error}') from None
