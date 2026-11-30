class PaymentProcessor:
        def process_payment(self,rider,amount):
            print(f"PaymentProcessor : Collected {amount} from {rider}")
class Ride:
    base_fare = 50
    def __init__(self,rider,distanec_km):
        self.rider = rider  
        self.distance_km = distanec_km
        self.payment = PaymentProcessor()

    @classmethod
    def update_base_fare(cls,new_fare):
        cls.base_fare = new_fare

    def calculate_fare(self):
       return  Ride.base_fare + (self.distance_km * 12)

    def complete_ride(self):
        fare = self.calculate_fare()
        self.payment.process_payment(self.rider,fare)


class PremiumRide(Ride):
    def __init__(self,rider,distance_km,car_model):
        super().__init__(rider,distance_km)
        self.car_model = car_model 

    def calculate_fare(self):
        return super().calculate_fare() + 100


rider = input("Enter Rider:")
distance = int(input("Enter traveldistance:"))

carmod = input("Car:")

r1 =Ride(rider,distance)
r1.complete_ride()
Ride.base_fare = 100
r1.complete_ride()
p1 = PremiumRide(rider,distance,carmod)


p1.complete_ride()











    
