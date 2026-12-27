"""Тесты модуля database."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import database  # noqa: E402


class TestUchet(unittest.TestCase):
    def setUp(self):
        # база создаётся в памяти, рабочий файл не трогаем
        self.baza = database.otkryt_bazu(":memory:")
        database.dobavit(self.baza, "001", "ноутбук", "Lenovo V15", "Петров", 45000)

    def tearDown(self):
        self.baza.close()

    def test_dobavlenie(self):
        self.assertEqual(len(database.spisok(self.baza)), 1)

    def test_povtor_nomera(self):
        rezultat = database.dobavit(self.baza, "001", "монитор", "AOC", "Орлов", 9000)
        self.assertFalse(rezultat)

    def test_otricatelnaya_cena(self):
        with self.assertRaises(ValueError):
            database.dobavit(self.baza, "002", "монитор", "AOC", "Орлов", -1)

    def test_peredacha(self):
        self.assertTrue(database.peredat(self.baza, "001", "Орлов"))
        self.assertEqual(database.naiti(self.baza, "001")[3], "Орлов")

    def test_spisanie(self):
        self.assertTrue(database.spisat(self.baza, "001"))
        self.assertEqual(database.itogi(self.baza), (0, 0))

    def test_spisannoe_nelzya_peredat(self):
        database.spisat(self.baza, "001")
        self.assertFalse(database.peredat(self.baza, "001", "Орлов"))


if __name__ == "__main__":
    unittest.main()
