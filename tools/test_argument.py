import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import argument as a

GOOD = """a | given | Premise one. |
t | test | Open premise. |
c | so | Conclusion. | a
o | so? | Open conclusion. | a, t
"""


def rules(text):
    return {e.split(': ')[1].split(' ')[0] for e in a.lint_argument(a.parse(text))}


class Argument(unittest.TestCase):
    def test_good(self):
        self.assertEqual(a.lint_argument(a.parse(GOOD)), [])
        # leaf lines that nothing uses are conclusions, so they are allowed
    def test_a1_duplicate(self):
        self.assertIn('A1', rules(GOOD + 'a | given | Again. |\n'))
    def test_a2_missing(self):
        self.assertIn('A2', rules(GOOD + 'x | so | Y. | nowhere\n'))
    def test_a3_def_with_from(self):
        self.assertIn('A3', rules('a | given | P. |\nd | def | D. | a\nc | so | C. | a, d\n'))
    def test_a4_empty_conclusion(self):
        self.assertIn('A4', rules(GOOD + 'x | so | Y. |\n'))
    def test_a5_forward(self):
        self.assertIn('A5', rules('c | so | C. | a\na | given | P. |\n'))
    def test_a6_cycle(self):
        self.assertIn('A6', rules('a | so | A. | b\nb | so | B. | a\n'))
    def test_a7_plain_on_test(self):
        self.assertIn('A7', rules('t | test | T. |\nc | so | C. | t\n'))
    def test_a8_open_without_test(self):
        self.assertIn('A8', rules('a | given | P. |\no | so? | O. | a\n'))
    def test_a9_noise(self):
        self.assertIn('A9', rules(GOOD + 'n | given | Unused. |\n'))
    def test_a10_name(self):
        self.assertIn('A10', rules('Bad_Name | given | P. |\nc | so | C. | Bad_Name\n'))
    def test_d3_hidden_dependency(self):
        errs = a.lint_support({'x': {'needs': []}, 'y': {'needs': []}}, {'x', 'y'},
                              {'x': 'Uses yellow things.', 'y': ''}, {'x': ['X'], 'y': ['yellow']})
        self.assertTrue(any('D3' in e for e in errs))
    def test_d1_d2(self):
        errs = a.lint_support({'x': {'needs': ['z']}}, {'x', 'y'}, {}, {})
        self.assertTrue(any('D1' in e for e in errs) and any('D2' in e for e in errs))


if __name__ == '__main__':
    unittest.main()
