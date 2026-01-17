from abc import ABC, abstractmethod

class OM_MovieTheatre(ABC):
    @abstractmethod
    def OM_calculate_total_price(self):
        pass

    @abstractmethod
    def OM_generate_ticket(self):
        pass

class OM_BookingTheatre(OM_MovieTheatre):
    def __init__(self):
        self.OM_movie_name = "Avengers Endgame"
        self.OM_movie_timing = "7:30 PM"
        self.OM_seat_price = 150

        self.OM_total_seats = int(input("Enter total seats to book: "))

    def OM_calculate_total_price(self):
        return self.OM_total_seats * self.OM_seat_price

    def OM_generate_seat_numbers(self):
        OM_seat_list = []
        for OM_i in range(1, self.OM_total_seats + 1):
            OM_seat_list.append(f"A{OM_i}")
        return OM_seat_list

    def OM_generate_ticket(self):
        OM_total_price = self.OM_calculate_total_price()
        OM_seats = self.OM_generate_seat_numbers()

        print("\n-------- MOVIE TICKET --------")
        print("Movie Name       :", self.OM_movie_name)
        print("Movie Timing     :", self.OM_movie_timing)
        print("Seat Price       : ₹", self.OM_seat_price)
        print("Total Seats Booked:", self.OM_total_seats)
        print("Seat Numbers     :", ", ".join(OM_seats))
        print("Total Price      : ₹", OM_total_price)
        print("------------------------------")

def OM_main():
    OM_booking = OM_BookingTheatre()
    OM_booking.OM_generate_ticket()
    print("Om Wala F122")

OM_main()
