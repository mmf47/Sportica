
import unittest
from Sport import Sport


class TestSport(unittest.TestCase):

    # Test 1: Check if a sport is created correctly
    def test_create_sport(self):
        sport = Sport(1, "Football")

        self.assertEqual(sport.sportID, 1)
        self.assertEqual(sport.name, "Football")

    # Test 2: Check if getName returns the correct name
    def test_get_name(self):
        sport = Sport(2, "Basketball")

        self.assertEqual(sport.getName(), "Basketball")

    # Test 3: Check different sport names
    def test_different_names(self):
        names = ["Football", "Tennis", "Swimming", "Padel"]

        for name in names:
            with self.subTest(name=name):
                sport = Sport(3, name)
                self.assertEqual(sport.getName(), name)

    # Test 4: Check an empty sport name
    def test_empty_name(self):
        sport = Sport(4, "")

        self.assertEqual(sport.getName(), "")

    # Test 5: Check that missing information causes an error
    def test_missing_name(self):
        with self.assertRaises(TypeError):
            Sport(5)


if __name__ == "__main__":
    unittest.main()
