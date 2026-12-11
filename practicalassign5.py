# # Movie ticket booking System
# class ticket_error(Exception):
#     pass
# class MovieTicket:
    
#     def __init__(self,cutomer_name,number_of_tickets,ticket_price):
#         self.customer_name = cutomer_name
#         self.number_of_tickets = number_of_tickets
#         self.ticket_price = ticket_price

#     def cal_total_ticket_cost(self):
  
#         if self.number_of_tickets <= 0 :
#                 raise ticket_error("Tickets cannot be zero or negative...")
#         if self.ticket_price <=0:
#                 raise ticket_error("ticket price cannot be zero or negative")

#         return self.number_of_tickets * self.ticket_price

#     def name(self):
  
#         if self.customer_name is None:
#                 raise ticket_error("Invalid customer name..")

            
#         return self.customer_name

#     def display(self):

#         print(self.name())
#         print(self.cal_total_ticket_cost())


# try:
#     customer_name=input("Enter customer name:") 
#     total_tickets = int(input("Enter number of tickets:"))
#     ticket_price = int(input("Enter tickets price:"))
#     t1 = MovieTicket(customer_name,total_tickets,ticket_price)
#     t1.name()
#     t1.cal_total_ticket_cost()
#     t1.display()
    
# except ValueError:
#      print("Invlid data type entered")
 

   








     
# #hospial patient Manegement System
# import threading
# import time


# class Patient:
#     def __init__(self,patient_id,patient_name,disease_name):
#         self.Patient_ID = patient_id 
#         self.Patient_Name  = patient_name 
#         self.Disease_Name = disease_name 
        
        

#     def registration(self):
#         print("Patient Registering")
#         print(self.Patient_ID)
#         print(self.Patient_Name)
#         print(self.Disease_Name)
        
#         print(time.sleep(2))
#         print("Registration completed")


    
        
        
    
#     def Consultation(self):
#         print("Dr Aaayush is Consultating")
#         print(f"Patient for consultation PatientID ${self.Patient_ID}")
#         print(f"Patient name${self.Patient_Name}")
#         time.sleep(1)
#         print("Consultation finished")


# try:
#     pid = int(input("Enter id:"))
#     if pid <= 0:
#         raise ValueError("Patient id should be positive")
#     patient_name = input("Enter name:")
    
#     if patient_name.strip()=="":
#         raise ValueError("Patient name cannot be empty")
#     patient_disease = input("Enter disease")

#     if patient_disease.strip()=="":
#         raise ValueError("Patient Disease cannot be empty")

#     p1 = Patient(pid,patient_name,patient_disease)



#     t1 = threading.Thread(target=p1.registration())
#     t2 = threading.Thread(target=p1.Consultation())
#     t1.start()
#     t2.start()
#     t1.join()
#     t2.join()


# except ValueError as e:
#     print(e)
# except Exception as e:
#     print("Invalid input",e)



# # Q3: Simple Online Shopping Order Management System
import threading
import time

# # 1. Create Order class
class Order:
    def __init__(self, order_id, product_name, quantity, stock):
        if order_id.strip() == "" or not order_id.isalnum():##validating the order id for 
            raise ValueError("Invalid Order ID.")
        if quantity <= 0:
            raise ValueError("Quantity cannot be less than or equal to zero.")
        if quantity > stock:
            raise ValueError("Ordered quantity is greater than available stock.")

        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.stock = stock

    def place_order(self):
        print("\n[Order Processing Thread]")
        print(f"Order {self.order_id} for {self.quantity} x {self.product_name} is being processed...")
        time.sleep(1)

    def update_stock(self):
        print("\n[Stock Update Thread]")
        self.stock = self.stock - self.quantity
        print("Stock updated successfully.")
        time.sleep(1)

    def display_order(self):
        print("\n--- Order Summary ---")
        print("Order ID:", self.order_id)
        print("Product:", self.product_name)
        print("Quantity Ordered:", self.quantity)
        print("Updated Available Stock:", self.stock)

try:
    product = "Laptop"
    available_stock = 10
    print(f"Available Product: {product} (Stock: {available_stock})\n")

    oid = input("Enter Order ID: ")
    qty = int(input("Enter Quantity: "))

    order = Order(oid, product, qty, available_stock)

    t1 = threading.Thread(target=order.place_order)
    t2 = threading.Thread(target=order.update_stock)

    t1.start()
    t1.join()  # Process order first

    t2.start()
    t2.join()  # Update stock second

    order.display_order()

except ValueError as e:
    print("Error:", e)
   

