from datetime import datetime

from src.Domain.Hotel import HotelRes


class Controller:
    def __init__(self, repo):
        self.repo = repo
        # Requirement 1: Room configuration
        self.configuration_room = {"01": 1, "02": 2, "03": 2, "04": 4, "05": 4}

    def date_parser(self, date_str):
        # Fixes the "unconverted data remains" and format errors
        return datetime.strptime(date_str + ".2026", "%d.%m.%Y")

    def display_empty_rooms(self, arr_str, dep_str):
        user_arr = self.date_parser(arr_str)
        user_dep = self.date_parser(dep_str)

        if user_arr >= user_dep:
            raise ValueError("Departure must be after arrival.")

        available_rooms = []
        all_reservations = self.repo.get_all()

        for room_nr, capacity in self.configuration_room.items():
            is_occupied = False
            for res in all_reservations:
                if res.room_nr == room_nr:
                    # Check for date overlap
                    if not (res.departure_date <= user_arr or res.arrival_date >= user_dep):
                        is_occupied = True
                        break
            if not is_occupied:
                available_rooms.append((room_nr, f"{capacity} person"))
        return available_rooms

    def record_reservation(self, room_nr, name, guests, arr, dep):
        if not name:
            raise ValueError("Name cannot be empty.")

        # Validate capacity
        max_cap = self.configuration_room.get(room_nr)
        if not max_cap:
            raise ValueError("Invalid room number.")
        if int(guests) > max_cap:
            raise ValueError(f"Room {room_nr} only fits {max_cap} guests.")

        # Check if the room is actually free
        free_rooms = self.display_empty_rooms(arr, dep)
        if any(r[0] == room_nr for r in free_rooms):
            all_res = self.repo.get_all()
            new_id = max([int(r.res_id) for r in all_res]) + 1 if all_res else 0

            new_res = HotelRes(room_nr, f"{max_cap} person", str(new_id), name, str(guests), arr, dep)
            self.repo.add_res(new_res)
        else:
            raise ValueError(f"Room {room_nr} is occupied for those dates.")

    def get_all_reservations(self):
        return self.repo.get_all()