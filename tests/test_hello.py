# ...existing code...
import unittest
from io import StringIO
import sys
import os

# add project src directory to sys.path before importing the module under test
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from hello import say_hello

class TestHello(unittest.TestCase):
    def test_say_hello(self):
        # Redirect stdout to capture print statements
        captured_output = StringIO()
        old_stdout = sys.stdout
        try:
            sys.stdout = captured_output
            say_hello()
        finally:
            # Reset redirect.
            sys.stdout = old_stdout

        # Check if the output is as expected
        self.assertEqual(captured_output.getvalue().strip(), "Hello, World!")

if __name__ == '__main__':
    unittest.main()
# ...existing code...