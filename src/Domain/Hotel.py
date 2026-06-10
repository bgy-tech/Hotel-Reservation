from datetime import datetime
"""
This is the in the Domain directory, and i want to do a layered architecture solution using Python 3 with repository, controller, ans UI classes and object.
I want to do an exam ready minimal implementation of a console based application that helps manage the reservation process for a hotel in 2026. The hotel has 5 rooms, numbered each one from 01 to 05. A Room can be a 1 person, 2 person or 4 person room. Each Reservation is identified by a unique number and includes the room number , a non empty name , number of guests, arrival and departure dates. Implementation details:
1. a function that generated 1000 pseudo- random  reservation and writes them into txt.file . function will be valid and use real names(100 different names to choose from, where name = family + given e.g Popescu Ioan ) as well as realistic and different arrival and departure dates. This funcionality is called separatly from  program itself and we will use generate input data. Also room number and room type information is available in text file.
2.at program start up room configuration information and existring reservation data read from the input file.
create reservation. 
    the user enters desired arrival and departure dates. program will display available room in that period.  Then user enters room to be occupied(room number), name, guests number . If guest number for the given room is too much or name is None  errro message shown (raised Valueerror then catched in ui), Else reservation recorded.
3. delete reservation(s). User enters reservation number. If exists, deleted, else error message.
4.Display all reservations for a given dd.mm -dd.mm interval (25.06 -12.07). reservation displayed in ascending order of the arrival date. Show each calendars moths reservations in separate table, as shown below. For reservations spanning across a month boundary, display them in the table corrsponding to the arrival date. Example fro Februrary below:
|--------    |-------|-------|-----------|
|February     | Name     | Guests        |
|02.18 - 02.25|bogya anna| 4 person      |
 Something like that.Use textable for making the tablou . Make an exam ready minimal implemenatation program with these features, and then paste into chat the code so i can paste into my program
"""
class HotelRes:
    def __init__(self, room_nr, room_type, res_id, name, nr_guests, arr, dep):
        self.room_nr = room_nr
        self.room_type = room_type
        self.res_id = res_id
        self.name = name
        self.nr_guests = nr_guests
        self.arr = arr # Expected format "DD.MM"
        self.dep = dep # Expected format "DD.MM"

    @property
    def arrival_date(self):
        return datetime.strptime(self.arr + ".2026", "%d.%m.%Y")

    @property
    def departure_date(self):
        return datetime.strptime(self.dep + ".2026", "%d.%m.%Y")

    def __str__(self):
        return f"Room {self.room_nr} ({self.room_type}), ID: {self.res_id}, Name: {self.name}, Guests: {self.nr_guests}, Dates: {self.arr}-{self.dep}"