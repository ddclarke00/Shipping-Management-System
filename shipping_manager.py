'''Shipping Manager class for shipment manager program'''
'''author Dom Clarke '''
'''version 1.0 '''
'''since 1.0 '''

''' 
* OS: Windows 11
* IDE: VSCode
* Copyright : This is my own original work 
* based on specifications issued by our instructor
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified, nor used generative AI as a final draft. 
* I have not given other fellow student(s) access to my program.
'''
from package import Package
from hash_table import HashTable
from priority_queue import PriorityQueue

class ShippingManager:
    def __init__(self):
        self.priority_queue = PriorityQueue()
        self.hash_table = HashTable()

        #counter for ship ID
        self.next_id = 1001


    #create ship ID's w counter
    def generate_tracking_id(self):
        tracking_id = f"PKG{self.next_id}"

        self.next_id += 1

        return tracking_id


    #create new pkg w id, add to hash & queue. return pkg
    def add_package(self, recipient, destination, weight, priority):
        tracking_id = self.generate_tracking_id()

        pkg = Package(tracking_id, recipient, destination, weight, priority)

        self.hash_table.insert(tracking_id, pkg)
        self.priority_queue.enqueue(pkg)

        return pkg


    #search method using hash tbl
    def search_package(self, tracking_id):
        return self.hash_table.get(tracking_id)


    #process/deque next pkg
    # Changes pkg status to 'delivered' so processed packages can be still
    #kept in hash table for searches
    def process_next(self):
        pkg = self.priority_queue.dequeue()

        #ret none if empty queue
        if pkg is None:
            return None

        pkg.status = "Delivered"

        return pkg


    #Cancel/remove pkg
    # Remove cancelled pkg from queue, change status to cancelled to search
    #in hash tbl. Ret true if successful, false if unfound/not in queue
    def cancel_order(self, tracking_id):

        pkg = self.search_package(tracking_id)

        if pkg is None or pkg.status != "Waiting":
            return False

        if self.priority_queue.remove(tracking_id):
            pkg.status = "Cancelled"
            return True


        return False


    #get curr prio queue -- to use for gui & weight sort
    def get_queue(self):
        self.priority_queue.update_priority()

        #return copy
        return self.priority_queue.packages.copy()


    #Weight sort(low to high), insertion
    def sort_by_weight(self):
        #gets copy of queue
        packages = self.get_queue()

        #Insertion sort by weight (ascending)
        for i in range(1, len(packages)):
            
            current = packages[i]
            
            prev = i - 1

            #Heavier pkgs move forwatd
            while prev >= 0 and packages[prev].weight > current.weight:
                packages[prev + 1] = packages[prev]
                prev -= 1

            packages[prev + 1] = current

        return packages

    


    