from models.patient import Patient, get_all_patients, select_patient
def menu_patients():
    while True:
        print("\n=== Управление пациентами ===")
        print("1. Показать всех пациентов")
        print("2. Добавить пациента")
        print("3. Удалить пациента")
        print("4. Редактировать пациента")
        print("0. Назад в главное меню")
        choice = input("Выберите действие: ")

        if choice == "1":
            patients = get_all_patients()
            if not patients:
                print('Список пациентов пуст')
            else:
                print("\nСписок всех пациентов:")
                for p in patients:
                    print(f"ID:{p.id} {p.full_name} | Дата рождения: {p.birth_date} | Телефон: {p.phone} | Адрес: {p.address} |")
        
        elif choice == "2":
            print("\n=== Добавление нового пациента ===")
            full_name = input("ФИО пациента: ")
            birth_date = input("Дата рождения: ")
            phone = input("Телефон: ")
            address = input("Адрес: ")
        
            patient = Patient(
                full_name=full_name,
                birth_date=birth_date,
                phone=phone,
                address=address
            ) 
            patient.save()
            print("Пациент добавлен.")
        
        elif choice == "3":
            patient = select_patient()
            confirm = input(f"Вы уверены, что хотите удалить пациента '{patient.full_name}'? (да/нет): ")
            if confirm.lower() == "да":
                patient.delete()
                print("Пациент удален.")
            else:
                print("Удаление отменено.")
        
        elif choice == "4":
            patient = select_patient()
            print(f"\nРедактирование пациента: {patient.full_name}")
            print("(Оставьте поле пустым, чтобы не изменять)")
            new_name = input(f"Новое ФИО [{patient.full_name}]: ") or patient.full_name
            new_birth = input(f"Новая дата рождения [{patient.birth_date}]: ") or patient.birth_date
            new_phone = input(f"Новый телефон [{patient.phone}]: ") or patient.phone
            new_address = input(f"Новый адрес [{patient.address}]: ") or patient.address
            patient.full_name = new_name
            patient.birth_date = new_birth
            patient.phone = new_phone
            patient.address = new_address
            patient.save()
            print("Пациент обновлен.")
        
        elif choice == "0":
            break
        else:
            print("Неверный ввод.")