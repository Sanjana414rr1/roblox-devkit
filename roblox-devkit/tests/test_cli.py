import tempfile
import unittest
from pathlib import Path
from roblox_devkit.cli import inspect_project

class InspectionTests(unittest.TestCase):
    def test_mesh_and_empty_script(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p/'mesh.obj').write_text('f 1 2 3 4\n')
            (p/'empty.luau').touch()
            result = inspect_project(p, 1)
            self.assertEqual(result['meshes'][0]['estimated_triangles'], 2)
            self.assertEqual(result['scripts'], 1)
            self.assertEqual(len(result['warnings']), 2)
    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                inspect_project(Path(d)/'missing')
