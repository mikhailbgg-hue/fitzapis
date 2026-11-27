import unittest
from booking import Training


class TestBooking(unittest.TestCase):
    def setUp(self):
        self.t = Training("Пилатес", "Петров И.И.", "Ср 18:00", capacity=1)

    def test_book_success(self):
        self.assertTrue(self.t.book("anna"))
        self.assertEqual(self.t.free_places, 0)

    def test_no_free_places(self):
        self.t.book("anna")
        self.assertFalse(self.t.book("oleg"))

    def test_double_booking(self):
        self.t.book("anna")
        self.assertFalse(self.t.book("anna"))

    def test_cancel(self):
        self.t.book("anna")
        self.assertTrue(self.t.cancel("anna"))
        self.assertEqual(self.t.free_places, 1)


if __name__ == "__main__":
    unittest.main()
