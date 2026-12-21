import subprocess
import sys
import unittest
from pathlib import Path


class StudentGradeCalculatorTests(unittest.TestCase):
    def test_hudson_with_marks_99_100_999(self):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            input="Hudson\n99\n100\n999\n",
            capture_output=True,
            text=True,
            check=True,
        )

        self.assertIn("Name: Hudson", result.stdout)
        self.assertIn("Average: 399.33", result.stdout)
        self.assertIn("Grade: A", result.stdout)


if __name__ == "__main__":
    unittest.main()
