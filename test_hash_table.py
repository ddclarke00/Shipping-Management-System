
import unittest
from hash_table import HashTable
from package import Package


class TestHashTable(unittest.TestCase):

    #create new hash tbl for each test
    def setUp(self):
        self.hash_table = HashTable()


    #Test insert
    #check return True, size, and get
    def test_insert(self):
        #sample
        package = Package("PKG1001", "John Smith", "Des Moines", 5.5, 2)

        #Insert into table
        result = self.hash_table.insert(package.tracking_id, package)

        #Check
        self.assertTrue(result)

        self.assertEqual(self.hash_table.size, 1)

        self.assertIs(self.hash_table.get("PKG1001"), package)



    #Test get
    #check insert, existing returns correct, nonexistent return none
    def test_get(self):

        #sample
        package = Package("PKG1002", "Jane Jones", "Ames", 3.2, 1)

        #Insert
        self.hash_table.insert(package.tracking_id, package)

        #Check existing
        self.assertIs(self.hash_table.get("PKG1002"), package)

        #Check nonexist
        self.assertIsNone(self.hash_table.get("PKG9999"))


    #Test remove
    #check remove, size, and nonexistent package
    def test_remove(self):
        #sample
        package = Package("PKG1003", "Bob Smith", "Ankeny", 4.0, 2)

        #insert
        self.hash_table.insert(package.tracking_id, package)

        #Remove package
        result = self.hash_table.remove("PKG1003")

        #check removal
        self.assertTrue(result)

        self.assertEqual(self.hash_table.size, 0)

        self.assertIsNone(self.hash_table.get("PKG1003"))

        #Check nonexist
        self.assertFalse(self.hash_table.remove("PKG9999"))


    #Test storage on collision/linear probing
    def test_collision(self):
        #samples w same hash index
        package1 = Package("PKG1001", "Jack Smith", "Des Moines", 5.0, 2)

        package2 = Package("PKG1010", "Jane Carter", "Ames", 8.0, 1)

        #verify same start bucket
        self.assertEqual(
            self.hash_table.hash_function("PKG1001"),
            self.hash_table.hash_function("PKG1010")
        )

        #Insert both packages
        self.hash_table.insert(package1.tracking_id, package1)

        self.hash_table.insert(package2.tracking_id, package2)

        #Check packages stored
        self.assertEqual(self.hash_table.size, 2)

        self.assertIs(self.hash_table.get("PKG1001"), package1)
        self.assertIs(self.hash_table.get("PKG1010"), package2)


    #Test deleted bucket handling
    #make sure package removal doesn't block searching pkgs that colided
    #new pkgs can reuse deleted buckets
    def test_deleted_bucket(self):

        #samples w same hash index
        package1 = Package("PKG1001", "Jack Smith", "Des Moines", 5.0, 2)
        package2 = Package("PKG1010", "Jane Carter", "Ames", 8.0, 1)
        package3 = Package("PKG1100", "Bob Smith", "Ankeny", 4.0, 2)

        #Insert two pkgs
        self.hash_table.insert(package1.tracking_id, package1)
        self.hash_table.insert(package2.tracking_id, package2)

        #Save index and remove one pkg
        deleted_index = self.hash_table.hash_function("PKG1001")

        self.hash_table.remove("PKG1001")

        #Check second pkg can be found
        self.assertIs(self.hash_table.get("PKG1010"), package2)

        #Insert third pkg
        self.hash_table.insert(package3.tracking_id, package3)

        #Check deleted index reused
        self.assertEqual(
            self.hash_table.table[deleted_index],  ("PKG1100", package3)
        )


    #Test resizing
    #Check table resizes and pkgs remain
    def test_resize(self):

        #Save start cap
        original_capacity = len(self.hash_table.table)

        #Add pkgs to trigger resize
        for i in range(9):
            package = Package(f"PKG{i}", "Jack Test", "Des Moines", 5.0, 2)
            self.hash_table.insert(package.tracking_id, package)

        #Check table doubled
        self.assertEqual(len(self.hash_table.table), original_capacity * 2)

        #Check pkg cnt
        self.assertEqual(self.hash_table.size, 9)

        #Check pkgs still exist
        for i in range(9):
            self.assertIsNotNone(self.hash_table.get(f"PKG{i}"))



if __name__ == "__main__":
    # Learned about verbosity. for more understandable test results
    # Not sure how I hadn't used it before
    unittest.main(verbosity=2)