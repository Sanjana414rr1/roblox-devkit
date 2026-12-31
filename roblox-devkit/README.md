# Roblox DevKit

Early-stage, independent, read-only project inspection toolkit for Roblox developers. Not affiliated with Roblox Corporation.

## Quick start
Requires Python 3.9+. No runtime dependencies.

```powershell
python -m pip install -e .
roblox-devkit examples --triangle-budget 10000
python -m unittest discover -s tests
```

The CLI reports Lua/Luau file counts, empty scripts, estimated OBJ triangle counts and budget warnings in JSON. Exit code 1 indicates warnings. OBJ estimates assume polygon triangulation into n-2 triangles; this is not a mesh integrity validator. No files are modified.

## Roadmap
Luau syntax checks, Blender integration, backups and runtime performance reporting are planned, not implemented. No adoption or download claims are made.

## License
MIT license; the publishing owner must replace the copyright placeholder before release.
