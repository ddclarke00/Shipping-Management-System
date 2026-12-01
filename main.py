'''Main class for shipment manager program/runs gui'''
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


import tkinter as tk
from gui import ShippingGUI

#create window
root = tk.Tk()

#Init gui
app = ShippingGUI(root)

root.mainloop()

