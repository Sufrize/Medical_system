from models.specialization import Specialization, get_all_specializations, get_specialization_by_id, get_specialization_by_name
def menu_specializations():
    while True:
        print("\n=== Управление специализациями ===")
        print("1. Показать все специализации")
        print("2. Добавить специализацию")
        print("3. Удалить специализацию")
        print("4. Редактировать специализацию")
        print("0. Назад в главное меню")
        choice = input("Выберите действие: ")

        if choice == "1":
            specializations = get_all_specializations()
            if not specializations:
                print('Список специализаций пуст')
            else:
                print("\nСписок всех специализаций:")
                for s in specializations:
                    print(f"ID:{s.id} {s.name}")
        
        elif choice == "2":
            print("\n=== Добавление новой специализации ===")
            name = input("Название: ")
        
            specialization = Specialization(
                name=name
            )
            try:
                specialization.save()
                print("Специализация добавлена.")
            except:
                print(f"Ошибка. Возможно специализация уже существует.")
        
        elif choice == "3":
            print("\n=== Удаление специализации ===")
            name = input("\nВведите название специализации для удаления: ")
            specialization = get_specialization_by_name(name)
            if not specialization:
                print("Специализация с таким названием не найдена. Попробуйте снова.")
                continue
            print(f"\nНайдена специализация:")
            print(f"  ID: {specialization.id} | {specialization.name}")
                
            confirm = input(f"Удалить специализацию '{specialization.name}'? (да/нет): ")
            if confirm.lower() == "да":
                try:
                    specialization.delete()
                    print("Специализация удалена.")
                except:
                    print("Ошибка при удалении.")
            else:
                print("Удаление отменено.")
        
        elif choice == "4":
            print("\n=== Редактрование специализации ===")
            name = input("\nВведите название специализации для редактирования: ")
            specialization = get_specialization_by_name(name)
            if not specialization:
                print("Специализация с таким названием не найдена. Попробуйте снова.")
                continue
            print(f"\nНайдена специализация:")
            print(f"  ID: {specialization.id} | {specialization.name}")
                
            new_name = input(f"Новое название '{specialization.name}': ").strip()
            if not new_name:
                print("Изменения отменены (название не может быть пустым).")
                continue
            
            specialization.name = new_name
            try:
                specialization.save()
                print("Специализация обновлена.")
            except:
                print(f"Ошибка при обновлении")
        
        elif choice == "0":
            break
        else:
            print("Неверный ввод.")