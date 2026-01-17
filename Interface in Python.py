from abc import ABC, abstractmethod
class OM_AmusementParkInterface(ABC):
    @abstractmethod
    def OM_show_ride_details(self):
        pass

    @abstractmethod
    def OM_calculate_total_price(self):
        pass

    @abstractmethod
    def OM_generate_ticket(self):
        pass

class OM_AmusementPark(OM_AmusementParkInterface):
    def __init__(self):
        self.OM_park_name = "WonderLand Amusement Park"
        self.OM_ride_name = "Roller Coaster"
        self.OM_ride_time = "5:00 PM"
        self.OM_ticket_price = 300
        self.OM_total_rides = 3

    def OM_show_ride_details(self):
        return f"Ride: {self.OM_ride_name} at {self.OM_ride_time}"

    def OM_calculate_total_price(self):
        return self.OM_ticket_price * self.OM_total_rides

    def OM_generate_ticket(self):
        OM_total_price = self.OM_calculate_total_price()

        print("\n------ AMUSEMENT PARK TICKET ------")
        print("Park Name        :", self.OM_park_name)
        print("Ride Name        :", self.OM_ride_name)
        print("Ride Timing      :", self.OM_ride_time)
        print("Price Per Ride   : ₹", self.OM_ticket_price)
        print("Total Rides      :", self.OM_total_rides)
        print("Total Price      : ₹", OM_total_price)
        print("----------------------------------")

def OM_main():
    OM_park = OM_AmusementPark()
    print(OM_park.OM_show_ride_details())
    OM_park.OM_generate_ticket()
    print("Om Wala F122")

OM_main()
