import unittest
from app_mod import score_tool_call
class T(unittest.TestCase):
    def test_tool(self):
        self.assertTrue(score_tool_call('get_order', {'id': '1'}, 'get_order', {'id': '1'})['exact_match'])
        self.assertFalse(score_tool_call('get_order', {'id': '2'}, 'get_order', {'id': '1'})['exact_match'])
if __name__ == '__main__': unittest.main()
