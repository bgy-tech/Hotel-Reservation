
from src.UI.ui import *
from src.Repository.text_repo import *
from src.Repository.load_file import *
from src.Controller.service import *


repo = TextFileRepo("reservations.txt")
controller = Controller(repo)
ui = UI(controller)

if __name__ == "__main__":
    generate_reservations()
    ui.run()
