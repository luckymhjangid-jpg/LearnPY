import random
import datetime
import asyncio
import time 
import threading 

def notify(func):
    def wrapper(*args,**kwargs):
        print("--- Sending update ----")
        result = func(*args,**kwargs)
        print("---Update Sent ---") 
        return result
    return wrapper


APP_NAME = "ZomatoClone"
def delivery_tag(city):
    global APP_NAME
    tag = f"{APP_NAME} - {city}"
    msg = "Order:"
    def show_note(food):
        nonlocal msg
        print(f"{msg} {tag}|Pizza")
    return show_note

#custom error
class orderError(Exception):
    pass

class Foodorder:
    def __init__(self,customer,item):
        self.customer = customer
        self.item = item
        self.__status = "PENDING"
        self.order_id = random.randint(100,999)
        self.order_date = datetime.date.today()

    def display(self):
        print("Customer Name:",self.customer)
        print("Order:",self.item)
        print("Order status",self.__status)
        print("Order id",self.order_id )
        print("Order date",self.order_date)

    def get_status(self):
        return self.__status

    @notify
    def place_order(self):
        if self.__status =='PLACED':
            raise orderError("Order already placed")
        else:
            self.__status ="PLACED"
            print("ORDER PLACED!")


    async def check_kitchen(self):
        print(f"Checking Kitchen for food {self.item}")
        await asyncio.sleep(2)
        print(f"{self.item} is ready")

    


class ExpressOrder(Foodorder):
    def __init__(self,customer,item,delivery_partner):
        super().__init__(customer,item)
        self.delivery_partner = delivery_partner

    def display(self):
        super().display()
        print("Delivery Partner:",self.delivery_partner)

    @notify
    def deliver_order(self):
        print(f"{self.delivery_partner} delivered {self.item} to {self.customer}")

def print_receipt(order):
    print("Printing receipt")
    time.sleep(2)
    order.display()




def track_steps(order):
    yield f" {order.item}: Kitchen is cooking"
    yield f" {order.item}: Rider picked up food"
    yield f" {order.item}: Rider is at your door!"


o1 = Foodorder("Ravi", "GulamJamun")
o1.display()
mumbai_note = delivery_tag("mumbai")
mumbai_note("pizza")
try:
    o1.place_order()
    o1.place_order()
    o1.place_order()
except orderError as e:
    print("Error:",e)




for step in track_steps(o1):
    print(step)

e1 = ExpressOrder("laxman", "Malai kofta","jhon smith")
e1.display()
e1.deliver_order()
asyncio.run(o1.check_kitchen())

t1 = threading.Thread(target=print_receipt,args=(o1,))
t1.start()
t1.join()

            
        
        






    


    

        