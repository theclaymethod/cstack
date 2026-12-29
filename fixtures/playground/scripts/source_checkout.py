"""Resolve the owning C Stack checkout for fixtures and generated workspaces."""

import json
from pathlib import Path


def read_object(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise SystemExit(f'Cannot read {path}: {error}') from None
    if not isinstance(data, dict):
        raise SystemExit(f'Expected a JSON object in {path}')
    return data


def locate(explicit, project):
    project = Path(project).resolve()
    if explicit is not None:
        candidates = [Path(explicit).resolve()]
    else:
        metadata = project / '.cstack-source.json'
        candidates = []
        if metadata.exists():
            source = read_object(metadata).get('source')
            if not isinstance(source, str) or not source.strip() or '\0' in source:
                raise SystemExit(f'Expected a source path in {metadata}. Use --source to override it.')
            candidates.append(Path(source).resolve())
        candidates.extend(project.parents)
        candidates.append(project.parent / 'cstack')
    for candidate in candidates:
        manifest = candidate / 'plugin.json'
        if manifest.is_file() and read_object(manifest).get('name') == 'cstack' and (candidate / 'skills/hill-climb/SKILL.md').is_file():
            return candidate
    if explicit is not None:
        raise SystemExit(f'Invalid C Stack checkout: {candidates[0]}. Expected plugin.json and skills/hill-climb/SKILL.md')
    raise SystemExit('Use --source with a C Stack checkout')
