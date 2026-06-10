class UI:
    def __init__(self, controller):
        self.controller = controller

    def print_menu(self):
        print("\n--- Hotel Manager 2026 ---")
        print("1. Create reservation")
        print("2. Delete reservation")
        print("3. Display all reservations")
        print("6. Exit")

    def run(self):
        while True:
            self.print_menu()
            choice = input("Choice: ")
            try:
                if choice == "1":
                    arr = input("Arrival (dd.mm): ")
                    dep = input("Departure (dd.mm): ")

                    empty = self.controller.display_empty_rooms(arr, dep)
                    print("Available rooms:", empty)

                    r_nr = input("Room number: ")
                    name = input("Guest name: ")
                    guests = input("Number of guests: ")

                    self.controller.record_reservation(r_nr, name, guests, arr, dep)
                    print("Reservation created!")

                elif choice == "3":
                    for res in self.controller.get_all_reservations():
                        print(res)

                elif choice == "6":
                    break
                else:
                    print("Invalid choice.")
            except Exception as e:
                print(f"ERROR: {e}")