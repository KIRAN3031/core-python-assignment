def book_seat(total_seats, booked_seats, seat_to_book):
    if seat_to_book in booked_seats or seat_to_book > total_seats or seat_to_book < 1:
        return booked_seats, "Seat booking failed or already booked."
    booked_seats.append(seat_to_book)
    return booked_seats, "Seat booked successfully."

def cancel_seat(booked_seats, seat_to_cancel):
    if seat_to_cancel in booked_seats:
        booked_seats.remove(seat_to_cancel)
        return booked_seats, "Seat cancellation successful."
    return booked_seats, "Seat not found in bookings."

def input_seats():
    total_seats = int(input("Enter total number of seats: "))
    booked = input("Enter booked seats separated by spaces: ")
    if booked.strip():
        booked_seats = list(map(int, booked.split()))
    else:
        booked_seats = []
    seat_to_book = int(input("Enter seat number to book: "))
    seat_to_cancel = int(input("Enter seat number to cancel: "))
    return total_seats, booked_seats, seat_to_book, seat_to_cancel

total_seats, booked_seats, book_seat_num, cancel_seat_num = input_seats()
booked_seats, msg1 = book_seat(total_seats, booked_seats, book_seat_num)
booked_seats, msg2 = cancel_seat(booked_seats, cancel_seat_num)
available_seats = [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]

print(msg1)
print(msg2)
print("Available seats:", available_seats)