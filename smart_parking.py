class ParkingSystem:
    def __init__(self, total_slots=50):
        self.total_slots = total_slots
        self.available_slots = list(range(1, total_slots + 1))
        self.occupied_slots = {}

    def vehicle_entry(self, vehicle_number):
        if vehicle_number in self.occupied_slots:
            print("This vehicle is already parked.")
            return

        if not self.available_slots:
            print("Parking is Full!")
            return

        slot = self.available_slots.pop(0)
        self.occupied_slots[vehicle_number] = slot
        print(f"Vehicle {vehicle_number} allocated Slot {slot}.")

    def vehicle_exit(self, vehicle_number):
        if vehicle_number not in self.occupied_slots:
            print("Vehicle not found!")
            return

        slot = self.occupied_slots.pop(vehicle_number)
        self.available_slots.append(slot)
        self.available_slots.sort()
        print(f"Vehicle {vehicle_number} exited. Slot {slot} is now available.")

    def display_available(self):
        print(f"Total slots: {self.total_slots}")
        print(f"Available slots: {len(self.available_slots)}")
        print(f"Occupied slots: {len(self.occupied_slots)}")


def main():
    parking = ParkingSystem()

    while True:
        print("\n--- Smart Parking Management System ---")
        print("1. Vehicle Entry")
        print("2. Vehicle Exit")
        print("3. Display Available Slots")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            vehicle = input("Enter vehicle number: ").strip().upper()
            if vehicle:
                parking.vehicle_entry(vehicle)
            else:
                print("Vehicle number cannot be empty.")
        elif choice == 2:
            vehicle = input("Enter vehicle number: ").strip().upper()
            parking.vehicle_exit(vehicle)
        elif choice == 3:
            parking.display_available()
        elif choice == 4:
            print("Thank you for using the parking system.")
            break
        else:
            print("Invalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
