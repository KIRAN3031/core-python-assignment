def calculate_fare(distance, base_fare=50, rate_per_km=10):
    return base_fare + (distance * rate_per_km)

def input_trips():
    distances_input = input("Enter trip distances in km separated by spaces: ")
    try:
        return list(map(float, distances_input.split()))
    except ValueError:
        print("Invalid input. Please enter numeric distances only.")
        return []

trips = input_trips()
total_fare = 0

for i, distance in enumerate(trips, start=1):
    fare = calculate_fare(distance)
    print(f"Trip {i}: ${int(fare)}")
    total_fare += fare

print(f"Total Fare: ${int(total_fare)}")