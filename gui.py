'''GUI class for shipment manager program'''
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
from tkinter import messagebox, ttk
from shipping_manager import ShippingManager


class ShippingGUI:
    def __init__(self, root):

        self.root = root
        self.manager = ShippingManager()

        # title/size
        self.root.title("Shipping Management System")
        self.root.geometry("800x600")

        #heading
        self.title_label = tk.Label(
            self.root,
            text="Shipping Management System",
            font=("Arial", 18, "bold")
        )
        
        self.title_label.pack(pady=20)

        #gui cleanup/framing
        #top inputs/btns
        self.top_frame = tk.Frame(self.root)
        self.top_frame.pack(pady=5, fill="x")

        #LS/pkg input
        self.left_frame = tk.Frame(self.top_frame)
        self.left_frame.pack(side="left", padx=30)

        #RS/pkg btns
        self.right_frame = tk.Frame(self.top_frame)
        self.right_frame.pack(side="right", padx=60)

        #put inputs in rows
        self.input_frame = tk.Frame(self.left_frame)
        self.input_frame.pack(pady=5)

        #recipient
        tk.Label(self.input_frame, text="Recipient:").grid(row=0, column=0, 
                                                           padx=10, pady=5)

        self.recipient_entry = tk.Entry(self.input_frame, width=30)

        self.recipient_entry.grid(row=0, column=1, pady=5)


        #Dest
        tk.Label(self.input_frame, text="Destination:").grid(row=1, column=0, 
                                                             padx=10, pady=5)

        self.destination_entry = tk.Entry(self.input_frame, width=30)

        self.destination_entry.grid(row=1, column=1, pady=5)


        #Wt
        tk.Label(self.input_frame, text="Weight (lbs):").grid(row=2, column=0, 
                                                              padx=10, pady=5)

        self.weight_entry = tk.Entry(self.input_frame, width=30)

        self.weight_entry.grid(row=2, column=1, pady=5)


        #Prio dropdown
        tk.Label(self.input_frame, text="Priority:").grid(row=3, column=0, 
                                                          padx=10, pady=5)

        self.priority_var = tk.StringVar(value="Medium")

        self.priority_menu = tk.OptionMenu(self.input_frame, self.priority_var,
                                            "Low", "Medium", "High", "Very High")
        
        self.priority_menu.grid(row=3, column=1, pady=5, sticky="w")


        #Add pkg btn
        self.add_button = tk.Button(
            self.left_frame,
            text="Add Package",
            command=self.add_package,
            width=20
            
        )
        self.add_button.pack(pady=5)


        #Process next pkg
        self.process_button = tk.Button(
            self.right_frame,
            text="Process Next Package",
            command=self.process_package,
            width=20
        )
        self.process_button.pack(pady=5)


        #Cancel btn
        self.cancel_button = tk.Button(
            self.right_frame,
            text="Cancel Selected Order",
            command=self.cancel_package,
            width=20
        )
        self.cancel_button.pack(pady=5)


        #Queue view/refresh btn
        self.queue_button = tk.Button(
            self.right_frame,
            text="Refresh Queue",
            command=self.show_queue,
            width=20
        )
        self.queue_button.pack(pady=5)


        #Wt sort btn
        self.sort_button = tk.Button(
            self.right_frame,
            text="Sort by Weight",
            command=self.show_weight_sort,
            width=20
        )
        self.sort_button.pack(pady=5)


        #Queue disp tbl
        columns = ("ID", "Recipient", "Destination", "Weight", "Priority", 
                   "Status")

        self.queue_table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=10
        )

        #Set headings/widths
        for col in columns:
            self.queue_table.heading(col, text=col)
            self.queue_table.column(col, width=110, anchor="center")

        self.queue_table.pack(pady=10, padx=20, fill="x")


        #Pkg search
        self.search_frame = tk.Frame(self.root)
        self.search_frame.pack(pady=10)

        tk.Label(self.search_frame, text="Tracking ID:").pack(side="left", 
                                                              padx=5)

        self.search_entry = tk.Entry(self.search_frame, width=20)
        self.search_entry.pack(side="left", padx=5)


        self.search_button = tk.Button(
            self.search_frame,
            text="Search Package",
            command=self.search_package
        )
        self.search_button.pack(side="left", padx=5)


    #Add pkg w gui input
    #w/input validation
    def add_package(self):

        recipient = self.recipient_entry.get().strip()
        destination = self.destination_entry.get().strip()
        weight_text = self.weight_entry.get().strip()

        #max weight 50 to avoid huge pkgs
        max_weight = 50

        #Validate inputs
        #empty boxes
        if not recipient or not destination:
            messagebox.showerror("Error", "Enter recipient and destination.")
            return

        try:
            weight = float(weight_text)
            if not 0 < weight <= max_weight:
                raise ValueError

        #wt validation
        except ValueError:
            messagebox.showerror("Error", "Enter a valid weight greater than " \
            "0 and 50 lbs or less")

            return

        #txt length
        if not 3 <= len(recipient) <= 50:
            messagebox.showerror("Error", "Recipient 3-50 characters.")
            return

        if not 3 <= len(destination) <= 50:
            messagebox.showerror("Error", "Destination must be 3-50 " \
            "characters.")
            return

        #Name char type 
        if not all(char.isalpha() or char in " -'." for char in recipient):
            messagebox.showerror("Error", "Recipient name contains invalid " \
            "characters.")

            return

        #Dest valid char, just using cities for project
        #This allows for addresses also
        if not all(char.isalnum() or char in " .,/#-" for char in destination):
            messagebox.showerror("Error", "Destination contains invalid " \
            "characters.")

            return
        

        #convert prio to num
        priorities = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
        priority = priorities[self.priority_var.get()]

        #Create pkg
        pkg = self.manager.add_package(recipient, destination, weight, priority)

        #Disp trackID
        messagebox.showinfo("Package Added",
                            f"Package added!\nTracking ID: {pkg.tracking_id}")


        #Clear
        self.recipient_entry.delete(0, tk.END)
        self.destination_entry.delete(0, tk.END)
        self.weight_entry.delete(0, tk.END)
        self.priority_var.set("Medium")

        #refresh queue view
        self.show_queue()


    #Show/refresh ordered queue display 
    def show_queue(self):

        #Clear rows
        for item in self.queue_table.get_children():
            self.queue_table.delete(item)

        packages = self.manager.get_queue()

        #Disp pkgs 
        for pkg in packages:
            self.queue_table.insert("", tk.END, values=(
                pkg.tracking_id,
                pkg.recipient,
                pkg.destination,
                f"{pkg.weight} lbs",
                pkg.priority,
                pkg.status
            ))


    #Process next pkg in queue
    def process_package(self):
        pkg = self.manager.process_next()

        #Check if empty
        if pkg is None:
            messagebox.showinfo("Queue Empty", "No packages waiting.")
            return

        #Show pkg
        messagebox.showinfo("Package Processed",
                            f"Package {pkg.tracking_id} out for delivery!")

        #Refresh queue
        self.show_queue()


    #Cancel selected pkg
    def cancel_package(self):

        selected = self.queue_table.selection()

        if not selected:
            messagebox.showerror("Error", "Select a package to cancel.")
            return

        #Get trackID
        tracking_id = self.queue_table.item(selected[0], "values")[0]

        #Cancel 
        if self.manager.cancel_order(tracking_id):
            messagebox.showinfo("Order Cancelled",
                                f"Package {tracking_id} cancelled.")

            self.show_queue()

        else:
            messagebox.showerror("Error", "Unable to cancel package.")

    #Search pkg by tracking id
    def search_package(self):

        tracking_id = self.search_entry.get().strip().upper()

        if not tracking_id:
            messagebox.showerror("Error", "Enter a tracking ID.")
            return

        #search hash tbl
        pkg = self.manager.search_package(tracking_id)


        if pkg is None:
            messagebox.showerror("Not Found", "Package not found.")
            return

        #Disp pkg info
        messagebox.showinfo(
            "Package Details",
            f"Tracking ID: {pkg.tracking_id}\n"
            f"Recipient: {pkg.recipient}\n"
            f"Destination: {pkg.destination}\n"
            f"Weight: {pkg.weight} lbs\n"
            f"Priority: {pkg.priority}\n"
            f"Status: {pkg.status}"
        )


    #disp sort by wt
    def show_weight_sort(self):

        #Clear
        for item in self.queue_table.get_children():
            self.queue_table.delete(item)

        #sort
        packages = self.manager.sort_by_weight()

        #disp
        for pkg in packages:
            self.queue_table.insert("", tk.END, values=(
                pkg.tracking_id,
                pkg.recipient,
                pkg.destination,
                f"{pkg.weight} lbs",
                pkg.priority,
                pkg.status
            ))






