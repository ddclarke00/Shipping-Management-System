import unittest
from priority_queue import PriorityQueue
from package import Package


class TestPriorityQueue(unittest.TestCase):

    #new queue for each test
    def setUp(self):
        self.queue = PriorityQueue()


    #test enqueue
    def test_enqueue(self):

        #samples
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 1)
        pkg2 = Package("PKG1002", "Jane Jones", "Ames", 2.3, 3)
        pkg3 = Package("PKG1003", "Bob Porter", "Knoxville", 1.0, 2)

        #Add pkgs
        self.queue.enqueue(pkg1)
        self.queue.enqueue(pkg2)
        self.queue.enqueue(pkg3)

        #Check queue size
        self.assertEqual(len(self.queue.packages), 3)

        #Check prio order
        self.assertIs(self.queue.packages[0], pkg2)
        self.assertIs(self.queue.packages[1], pkg3)
        self.assertIs(self.queue.packages[2], pkg1)


    #test dequeue
    def test_dequeue(self):
        #samples
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 1)
        pkg2 = Package("PKG1002", "Jane Jones", "Ames", 2.3, 3)
        pkg3 = Package("PKG1003", "Bob Porter", "Knoxville", 1.0, 2)

        #Add pkgs
        self.queue.enqueue(pkg1)
        self.queue.enqueue(pkg2)
        self.queue.enqueue(pkg3)

        #Remove 
        result = self.queue.dequeue()

        #Check correct pkg removed
        self.assertIs(result, pkg2)

        #Check size after
        self.assertEqual(len(self.queue.packages), 2)

        #Check next pkg
        self.assertIs(self.queue.packages[0], pkg3)

        #Remove other pkgs
        self.queue.dequeue()
        self.queue.dequeue()

        #test empty queue
        self.assertIsNone(self.queue.dequeue())


    #test peek
    def test_peek(self):

        #samples
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 1)
        pkg2 = Package("PKG1002", "Jane Jones", "Ames", 2.3, 3)
        pkg3 = Package("PKG1003", "Bob Porter", "Knoxville", 1.0, 2)

        #Check empty returns none
        self.assertIsNone(self.queue.peek())

        #Add pkgs
        self.queue.enqueue(pkg1)
        self.queue.enqueue(pkg2)
        self.queue.enqueue(pkg3)


        #Check highest prio returns
        self.assertIs(self.queue.peek(), pkg2)

        #Check size/make sure peeked pkg exists
        self.assertEqual(len(self.queue.packages), 3)


        #verify highest prio is still first
        self.assertIs(self.queue.packages[0], pkg2)


    #Test created_time tie breaker, fifo
    #used int for time, but same logic for time (lower num = earlier time)
    def test_tie_breaker(self):

        #samples w == priority
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 2)
        pkg2 = Package("PKG1002", "Jane Jones", "Ames", 2.3, 2)
        pkg3 = Package("PKG1003", "Bob Porter", "Knoxville", 1.0, 2)

        #Set creation times 
        pkg1.created_time = 100
        pkg2.created_time = 200
        pkg3.created_time = 300


        #Add pkgs unordered
        self.queue.enqueue(pkg3)
        self.queue.enqueue(pkg1)
        self.queue.enqueue(pkg2)


        #test dequeue order
        self.assertIs(self.queue.dequeue(), pkg1)
        self.assertIs(self.queue.dequeue(), pkg2)
        self.assertIs(self.queue.dequeue(), pkg3)


    #test prio aging
    #create 2 pkgs, simulate aging, check that aged up pkg moved up in queue
    def test_priority_aging(self):
        #samples
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 1)
        pkg2 = Package("PKG1002", "Jane Jones", "Ames", 2.3, 2)

        #Add pkgs
        self.queue.enqueue(pkg1)
        self.queue.enqueue(pkg2)

        #Check start order
        self.assertIs(self.queue.packages[0], pkg2)

        #'age' pkg1, moving it up, created first so will be first at = prio
        pkg1.updated_time -= 301

        #Update/check prio increased
        self.queue.update_priority()
        self.assertEqual(pkg1.priority, 2)

        #test queue reordered
        self.assertIs(self.queue.packages[0], pkg1)


    #Test that priority aging stops at max/4
    #start at prio 3, age, check that it's 4, age, check still 4
    def test_max_priority(self):

        #sample
        pkg1 = Package("PKG1001", "Dave Smith", "Des Moines", 5.4, 3)

        self.queue.enqueue(pkg1)

        #Sim aging 
        pkg1.updated_time -= 301

        #Update/check priority
        self.queue.update_priority()

        self.assertEqual(pkg1.priority, 4)

        #Sim age
        pkg1.updated_time -= 301

        #Update prio/check stays at 4
        self.queue.update_priority()

        self.assertEqual(pkg1.priority, 4)




if __name__ == "__main__":
    unittest.main(verbosity=2)