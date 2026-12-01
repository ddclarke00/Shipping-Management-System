import unittest
from shipping_manager import ShippingManager


class TestShippingManager(unittest.TestCase):

    def setUp(self):
        self.manager = ShippingManager()


    #add/search 
    def test_add_and_search(self):
        pkg = self.manager.add_package("John", "Des Moines", 5, 2)

        self.assertEqual(pkg.tracking_id, "PKG1001")
        self.assertIs(self.manager.search_package("PKG1001"), pkg)


    #test highest prio proccessed first
    def test_process_next(self):
        self.manager.add_package("John", "Des Moines", 5, 1)
        high_pkg = self.manager.add_package("Suzy", "Ames", 10, 3)

        processed = self.manager.process_next()

        self.assertIs(processed, high_pkg)
        self.assertEqual(processed.status, "Delivered")
        self.assertIs(self.manager.search_package("PKG1002"), high_pkg)


    #test weight sort/pkg cancellation - combined as im rushing
    def test_cancel_and_sort(self):

        pkg1 = self.manager.add_package("John", "Des Moines", 15, 2)
        pkg2 = self.manager.add_package("Jane", "Ames", 5, 1)
        pkg3 = self.manager.add_package("Bill", "Ankeny", 10, 3)

        #Cancel first
        self.assertTrue(self.manager.cancel_order(pkg1.tracking_id))
        self.assertEqual(pkg1.status, "Cancelled")
        self.assertIs(self.manager.search_package(pkg1.tracking_id), pkg1)

        #Check sorted and cancelled pkg1
        sorted_packages = self.manager.sort_by_weight()


        self.assertEqual(sorted_packages, [pkg2, pkg3])


if __name__ == "__main__":
    unittest.main(verbosity=2)