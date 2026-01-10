from utils.menu import main_menu
from utils.storage import load_data, save_data

if __name__ == "__main__":
    load_data()   # load saved data (if exists)
    try:
        main_menu()
    finally:
        save_data()   # always save before exit
