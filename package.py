'''Package class to be used in shipment manager program'''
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

class Package:
    def __init__(self, tracking_id, recipient, destination, weight, 
                 priority):
        
        self.tracking_id = tracking_id
        self.recipient = recipient
        self.destination = destination
        self.weight = weight
        self.priority = priority
        #Added created time for fifo tie breakers of equal priority
        self.created_time = time.time()
        self.updated_time = time.time()
        self.status = "Waiting"