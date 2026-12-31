import argparse
import json
from pathlib import Path

def inspect_project(root, budget=10000):
    root = Path(root)
    if not root.is_dir():
        raise ValueError('Project directory does not exist')
    meshes, warnings = [], []
    scripts = 0
    for path in sorted(root.rglob('*')):
        if not path.is_file() or path.is_symlink() or any(p in {'.git', '.venv', '__pycache__'} for p in path.relative_to(root).parts):
            continue
        name = path.relative_to(root).as_posix()
        if path.suffix.lower() in {'.lua', '.luau'}:
            scripts += 1
            if path.stat().st_size == 0:
                warnings.append(f'Empty script: {name}')
        if path.suffix.lower() == '.obj':
            triangles = 0
            with path.open(encoding='utf-8', errors='replace') as stream:
                for line in stream:
                    fields = line.split('#', 1)[0].split()
                    if fields and fields[0] == 'f':
                        triangles += max(0, len(fields)-3)
            meshes.append({'path': name, 'estimated_triangles': triangles})
            if triangles > budget:
                warnings.append(f'Mesh exceeds budget: {name}')
    return {'scripts': scripts, 'meshes': meshes, 'warnings': warnings}

def main():
    parser = argparse.ArgumentParser(description='Read-only Roblox project inspection')
    parser.add_argument('directory', type=Path)
    parser.add_argument('--triangle-budget', type=int, default=10000)
    args = parser.parse_args()
    if args.triangle_budget < 1:
        parser.error('Triangle budget must be positive')
    try:
        report = inspect_project(args.directory, args.triangle_budget)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return int(bool(report['warnings']))

if __name__ == '__main__':
    raise SystemExit(main())
