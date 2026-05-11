from database.db_manager import initialize_db
from ui.menu import show_main_menu
from ui.menu_patients import menu_patients
from ui.menu_doctors import menu_doctors
from ui.menu_specializations import menu_specializations
from ui.menu_medical_cards import menu_medical_cards
def main():
    initialize_db()
    while True:
        user_choice = show_main_menu()
        if user_choice == "1":
            menu_patients()
        elif user_choice == "2":
            menu_doctors()
        elif user_choice == "3":
            menu_specializations()
        elif user_choice == "4":
            menu_medical_cards()
        elif user_choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод.") 
if __name__ == "__main__": 
    main()