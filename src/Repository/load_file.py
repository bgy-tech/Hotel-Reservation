import random

from datetime import datetime,timedelta

def generate_reservations():
    family = ["Bogya", "Szabo", "Pap", "Olah", "Kovacs", "Tokes", "Csillag", "Matolcsy","Pusok", "Szatmari", "Lacko"]
    given = ["Anna", "David", "Jonatan", "Miklos", "Timea","Bence", "Attila", "Karoly", "Joska", "Tamas","Aron"]
    reservations = []
    #( room_nr, room_type, res_id, name, arr, dep)
    room_config = {"01":1 , "02":2, "03":2, "04":4, "05":4}
    for i in range(1000):
        room_nr = f"0{random.randint(1,5)}"
        room_type = f"{random.choice([1,2,4])} person"
        res_id = i
        name = random.choice(family) + " " + random.choice(given)
        nr_guests = room_type.split(" ")[0]
        arr = datetime(2026, 1, 1) + timedelta(days = random.randint(0,360))
        dep = arr + timedelta(days = random.randint(1,7))
        #( room_nr, room_type, res_id, name, nr_guests, arr, dep):
        res = f"{room_nr}, {room_type}, {res_id}, {name}, {nr_guests}, {arr.strftime('%d.%m')}, {dep.strftime('%d.%m')}"
        reservations.append(res)

    if not reservations:
        print("Error: No reservations were generated!")
        return

    with open("reservations.txt", "w") as f:
        for res in reservations:
            f.write(res + "\n")

    print("Successfully wrote 1000 lines to reservations.txt")






