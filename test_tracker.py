import unittest
from unittest.mock import patch
from tracker import add_expense, list_expenses, delete_expense

class TestTracker(unittest.TestCase):
    def setUp(self):
        self.test_data = {'expenses': [], 'budgets': {}, 'income': []}

    @patch('tracker.load')
    @patch('tracker.save')
    def test_add_expense(self, mock_save, mock_load):
        mock_load.return_value = self.test_data
        e = add_expense(50.0, 'food', 'lunch')
        self.assertEqual(e['amount'], 50.0)
        self.assertEqual(e['category'], 'food')
        mock_save.assert_called_once()

    @patch('tracker.load')
    @patch('tracker.save')
    def test_add_negative_amount(self, mock_save, mock_load):
        mock_load.return_value = self.test_data
        with self.assertRaises(ValueError):
            add_expense(-10, 'food')

if __name__ == '__main__':
    unittest.main()
