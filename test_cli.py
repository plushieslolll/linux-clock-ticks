import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-clock-ticks.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['900719925474099301', '100'], '', '9007199254740993.010000 CPU seconds')
        self.check(['19999999', '20000000'], '', '1.000000 CPU seconds')

    def test_examples(self):
        self.check(['150', '100'], '', '1.500000 CPU seconds')
        self.check(['3', '0'], '', None)

if __name__ == '__main__':
    unittest.main()
