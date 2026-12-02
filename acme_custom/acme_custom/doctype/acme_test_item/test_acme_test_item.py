EXTRA_TEST_RECORD_DEPENDENCIES = []

import frappe
from frappe.tests import IntegrationTestCase

class TestAcmeTestItem(IntegrationTestCase):
    def test_create(self):
        doc = frappe.get_doc({"doctype": "Acme Test Item", "item_name": "Test Item"})
        doc.insert()
        self.assertEqual(doc.item_name, "Test Item")
