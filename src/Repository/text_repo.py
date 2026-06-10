from src.Domain.Hotel import HotelRes

class TextFileRepo:
    def __init__(self, file_name):
        self.file_name = file_name
        self.data = []
        self.loading_data()

    def loading_data(self):
        try:
            with open(self.file_name, 'r') as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    part = line.split(", ")
                    # Ensure the line has all 7 required fields
                    if len(part) == 7:
                        new_res = HotelRes(part[0], part[1], part[2], part[3], part[4], part[5], part[6])
                        self.data.append(new_res)
        except FileNotFoundError:
            with open(self.file_name, 'w') as f: pass # Create file if missing

    def _save_file(self):
        with open(self.file_name, 'w') as file:
            for r in self.data:
                file.write(f"{r.room_nr}, {r.room_type}, {r.res_id}, {r.name}, {r.nr_guests}, {r.arr}, {r.dep}\n")

    def add_res(self, reservation):
        self.data.append(reservation)
        self._save_file()

    def get_all(self):
        return self.data