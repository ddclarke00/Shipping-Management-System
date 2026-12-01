'''Priority Queue class to be used in shipment manager program'''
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
import time

#Changing age factor to 2.5 min for presentations
class PriorityQueue:
    def __init__(self, age_factor=150):
        #queue
        self.packages = []

        #aging time, time(sec) before priority is increased
        #Age factor is shortened for presentations
        self.age_factor = age_factor

    #Order queue based on prio
    #Creation time as tie breaker
    #insertion sort style
    #likely used in other methods to order after changes
    def order_queue(self):
        #Go through pkg
        for i in range(1, len(self.packages)):
            current = self.packages[i]
            prev = i - 1

            #Move low prio pkgs back
            while prev >= 0 and (
                self.packages[prev].priority < current.priority or
                (self.packages[prev].priority == current.priority and
                 self.packages[prev].created_time > current.created_time)):
                    
                    self.packages[prev + 1] = self.packages[prev]
                    prev -= 1

            #Place pkg in correct position
            self.packages[prev + 1] = current


    #update package priority by wait time
    #reorders queue
    def update_priority(self):
        #Check pkgs and update prio
        for pkg in self.packages:

            #Check time since last update
            wait_time = time.time() - pkg.updated_time

            #Incr prio if necessary
            #prevent from going above prio 4/very high
            if wait_time >= self.age_factor and pkg.priority < 4:
                pkg.priority += 1

                pkg.updated_time = time.time()

        #Reorder queue
        self.order_queue()


    #enqueue
    #add packages, reorder after
    def enqueue(self, pkg):
        #Append pkg
        self.packages.append(pkg)

        #order queue
        self.order_queue()


    #dequeue
    #return None if empty, update priority, remove/return pkg at top
    def dequeue(self):
        if len(self.packages) == 0:
            return None

        self.update_priority()

        #Remove/return top
        return self.packages.pop(0)


    #peek
    #return none if empty, otherwise updates prio & shows top pkg 
    def peek(self):
        if len(self.packages) == 0:
            return None

        self.update_priority()

        return self.packages[0]


    #remove pkg
    #search by trackID, pop pkg obj/ret true or ret false if unfound
    def remove(self, tracking_id):
        for i in range(len(self.packages)):
            if self.packages[i].tracking_id == tracking_id:

                self.packages.pop(i)
                return True

        #if not found
        return False
        
        
    