import unittest
from main import calculate_energy_financials


class TestEnergyFinancials(unittest.TestCase):
    def test_empty_devices_list(self):
        """Test danh sách rỗng (Empty Boundary)"""
        empty_list = []
        result = calculate_energy_financials(empty_list)
        self.assertEqual(result, (0.0, 0.0, 0.0))
        self.assertIsInstance(result, tuple)

    def test_financials_with_discount(self):
        """Test mốc đạt hoặc vượt ngưỡng chiết khấu (>= 50,000 kWh)"""
        mock_devices = [
            {"id": "M01", "old_index": 10000, "new_index": 40000},
            {"id": "M02", "old_index": 5000, "new_index": 30000},
        ]
        expected_total_kwh = 55000.0
        expected_discount = 3.0
        expected_cost = 160050000.0
        total_kwh, discount, total_cost = calculate_energy_financials(
            mock_devices
        )

        self.assertEqual(total_kwh, expected_total_kwh)
        self.assertEqual(discount, expected_discount)
        self.assertAlmostEqual(total_cost, expected_cost, places=2)

    def test_financials_no_discount(self):
        """Test mốc không đạt ngưỡng chiết khấu (< 50,000 kWh)"""
        mock_devices = [
            {"id": "M01", "old_index": 0, "new_index": 20000},
            {"id": "M02", "old_index": 1000, "new_index": 26000},
        ]

        expected_total_kwh = 45000.0
        expected_discount = 0.0
        expected_cost = 135000000.0

        total_kwh, discount, total_cost = calculate_energy_financials(
            mock_devices
        )
        self.assertEqual(total_kwh, expected_total_kwh)
        self.assertEqual(discount, expected_discount)
        self.assertAlmostEqual(total_cost, expected_cost, places=2)


if __name__ == "__main__":
    unittest.main()