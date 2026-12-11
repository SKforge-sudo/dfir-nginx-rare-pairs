import json
import subprocess
import sys
import unittest
from pathlib import Path
from tool import parse, analyze

class TestTool(unittest.TestCase):
    def test_sample(self):
        lines = Path(__file__).with_name("sample.log").read_text().splitlines()
        rows = [parse(line) for line in lines]
        self.assertEqual(rows, [('x', 'y', 'Foo', '200'), ('x', 'y', 'Foo', '200'), ('x', 'z', 'foo', '404'), ('w', 'y', 'Foo', '404')])
        self.assertEqual(json.loads(json.dumps(analyze(rows))), [['z', 'foo']])
        self.assertFalse(analyze([]) and not isinstance(analyze([]), dict))
        

    def test_invalid_input(self):
        run = subprocess.run([sys.executable, str(Path(__file__).with_name("tool.py")), "-"],
                             input="bad input\n", capture_output=True, text=True)
        self.assertEqual(run.returncode, 1)
        self.assertEqual(json.loads(run.stdout)["invalid"], 1)

if __name__ == "__main__":
    unittest.main()
