import unittest

from app import SAMPLE_STOCK, catalog_payload


class CatalogTest(unittest.TestCase):
    def test_keeps_positive_items_in_order(self):
        first = {"sku": "sample-first", "quantity": 3}
        second = {"sku": "sample-second", "quantity": 1}
        self.assertEqual(catalog_payload((first, second)), {"count": 2, "items": [first, second]})

    def test_excludes_zero_and_negative_quantities(self):
        stock = ({"sku": "sample-zero", "quantity": 0}, {"sku": "sample-negative", "quantity": -9})
        self.assertEqual(catalog_payload(stock), {"count": 0, "items": []})

    def test_sample_catalog_returns_exactly_one_item(self):
        self.assertEqual(catalog_payload(SAMPLE_STOCK), {
            "count": 1,
            "items": [{"sku": "sample-blue", "quantity": 7}],
        })
