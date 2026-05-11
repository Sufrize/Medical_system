from models.doctor import Doctor, get_all_doctors, select_doctor
from models.specialization import get_all_specializations, get_specialization_by_id
def menu_doctors():
    while True:
        print("\n=== Управление врачами ===")
        print("1. Показать всех врачей")
        print("2. Добавить врача")
        print("3. Удалить врача")
        print("4. Редактировать врача")
        print("0. Назад в главное меню")
        choice = input("Выберите действие: ")

        if choice == "1":
            doctors = get_all_doctors()
            if not doctors:
                print('Список врачей пуст')
            else:
                print("\nСписок всех врачей:")
                for d in doctors:
                    spec = get_specialization_by_id(d.specialization_id)
                    spec_name = spec.name if spec else "Не указана"
                    print(f"  ID:{d.id} | ФИО: {d.full_name} | Специализация: {spec_name} | Телефон: {d.phone}")
        
        elif choice == "2":
            print("\n=== Добавление нового врача ===")
            full_name = input("ФИО врача: ")
            specializations = get_all_specializations()
            if not specializations:
                print("Добавьте специализации")
                continue
            
            print("\nДоступные специализации:")
            for s in specializations:
                print(f"  {s.id}. {s.name}")
            
            try:
                spec_id = int(input("ID специализации: "))
                if not get_specialization_by_id(spec_id):
                    print("Специализация с таким ID не найдена")
                    continue
            except ValueError:
                print("Некорректный ввод")
                continue
            
            phone = input("Телефон: ")
            doctor = Doctor(specialization_id=spec_id, full_name=full_name, phone=phone)
            doctor.save()
            print("Врач добавлен.")
        
        elif choice == "3":
            doctor = select_doctor()
            confirm = input(f"Вы уверены, что хотите удалить врача '{doctor.full_name}'? (да/нет): ")
            if confirm.lower() == "да":
                doctor.delete()
                print("Врач удален.")
            else:
                print("Удаление отменено.")
        
        elif choice == "4":
            doctor = select_doctor()
            print(f"\nРедактирование врача: {doctor.full_name}")
            print("(Оставьте поле пустым, чтобы не изменять)")
            new_name = input(f"Новое ФИО [{doctor.full_name}]: ") or doctor.full_name
            specializations = get_all_specializations()
            print("\nДоступные специализации:")
            for s in specializations:
                print(f"  {s.id}. {s.name}")
            try:
                new_spec_id = input(f"Новый ID специализации [{doctor.specialization_id}]: ")
                new_spec_id = int(new_spec_id) if new_spec_id else doctor.specialization_id
                if not get_specialization_by_id(new_spec_id):
                    print("Специализация с таким ID не найдена.")
                    new_spec_id = doctor.specialization_id
            except ValueError:
                new_spec_id = doctor.specialization_id
            
            new_phone = input(f"Новый телефон [{doctor.phone}]: ") or doctor.phone
            
            doctor.full_name = new_name
            doctor.specialization_id = new_spec_id
            doctor.phone = new_phone
            doctor.save()
            print("Врач обновлен.")
        
        elif choice == "0":
            break
        else:
            print("Неверный ввод.")