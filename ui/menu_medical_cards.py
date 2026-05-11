from models.patient import get_patient_by_id, select_patient
from models.medical_card import Medical_card, get_medical_card_by_patient_id, get_all_medical_cards
from ui.menu_records import menu_records
def menu_medical_cards():
    while True:
        print("\n=== Управление медкартами ===")
        print("1. Показать все медкарты")
        print("2. Добавить медкарту")
        print("3. Удалить медкарту")
        print("4. Редактировать медкарту")
        print("5. Управление записями")
        print("0. Назад в главное меню")
        choice = input("Выберите действие: ")

        if choice == "1":
            medical_cards = get_all_medical_cards()
            if not medical_cards:
                print('Список медкарт пуст')
            else:
                print("\nСписок всех медкарт:")
                for m in medical_cards:
                    patient = get_patient_by_id(m.patient_id)
                    patient_name = patient.full_name if patient else "Неизвестен"
                    print(f"ID:{m.id} | Пациент: {patient_name} | Создана: {m.creation_date}")
        
        elif choice == "2":
            print("\n=== Добавление медкарты ===")
            patient = select_patient()
            existing = get_medical_card_by_patient_id(patient.id)
            if existing:
                print(f"У пациента '{patient.full_name}' уже есть медкарта (ID: {existing.id})")
                continue
            creation_date = input('Введите дату создания: ')
            record = Medical_card(patient_id=patient.id, creation_date=creation_date)
            record.save()
            print(f"Медкарта создана.")
        
        elif choice == "3":
            patient = select_patient()
            medical_card = get_medical_card_by_patient_id(patient.id)
            if not medical_card:
                print(f"У пациента '{patient.full_name}' нет медкарты")
                continue
            confirm = input(f"Вы уверены, что хотите удалить медкарту пациента '{patient.full_name}'? (да/нет): ")
            if confirm.lower() == "да":
                medical_card.delete()
                print("Медкарта удалена.")
            else:
                print("Удаление отменено.")
        
        elif choice == "4":
            patient = select_patient()
            medical_card = get_medical_card_by_patient_id(patient.id)
            if not medical_card:
                print(f"У пациента '{patient.full_name}' нет медкарты.")
                continue
            print(f"\nРедактирование медкарты пациента: {patient.full_name}")
            print("(Оставьте поле пустым, чтобы не изменять)")
            new_date = input(f"Новая дата создания: ") or medical_card.creation_date
            medical_card.creation_date = new_date
            medical_card.save()
            print("Медкарта обновлена.")
        
        elif choice == "5":
            patient = select_patient()
            medical_card = get_medical_card_by_patient_id(patient.id)
            if not medical_card:
                print(f"У пациента '{patient.full_name}' нет медкарты. Сначала создайте медкарту.")
                continue
            menu_records(medical_card.id, patient)
        
        elif choice == "0":
            break
        else:
            print("Неверный ввод.")