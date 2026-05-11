from models.record import Record, get_records_by_medical_card_id, get_records_by_admission_date, get_record_by_id
from models.doctor import get_all_doctors, get_doctor_by_id
from models.specialization import get_specialization_by_id

def menu_records(medical_card_id, patient):
    while True:
        print(f"=== Записи в медкарте: {patient.full_name} ===")
        print("1. Показать все записи этого пациента")
        print("2. Добавить запись")
        print("3. Удалить запись")
        print("4. Редактировать запись")
        print("0. Назад к управлению медкартами")
        choice = input("Выберите действие: ")
        
        if choice == "1":
            records = get_records_by_medical_card_id(medical_card_id)
            if not records:
                print("Нет записей.")
            else:
                print(f"\nЗаписи пациента {patient.full_name}:")
                for rec in records:
                    doctor = get_doctor_by_id(rec.doctor_id)
                    doctor_name = doctor.full_name if doctor else "Неизвестен"
                    complaint = rec.complaint if rec.complaint else "не указаны"
                    diagnosis = rec.diagnosis if rec.diagnosis else "не указан"
                    treatment = rec.treatment if rec.treatment else "не указано"
                    
                    print(f"  ID: {rec.id}")
                    print(f"  Дата приема: {rec.admission_date}")
                    print(f"  Врач: {doctor_name}")
                    print(f"  Жалоба: {complaint}")
                    print(f"  Диагноз: {diagnosis}")
                    print(f"  Лечение: {treatment}")
        
        elif choice == "2":
            doctors = get_all_doctors()
            if not doctors:
                print("Нет врачей в системе.")
                continue
            print("\nДоступные врачи:")
            for d in doctors:
                spec = get_specialization_by_id(d.specialization_id)
                spec_name = spec.name if spec else "Не указана"
                print(f" ID: {d.id}. {d.full_name} | {spec_name}")
            try:
                doctor_id = int(input("ID врача: "))
                if not get_doctor_by_id(doctor_id):
                    print("Врач с таким ID не найден")
                    continue
            except ValueError:
                print("Некорректный ввод")
                continue
            
            admission_date = input("Дата приема: ")
            complaint = input("Жалобы: ")
            diagnosis = input("Диагноз: ")
            treatment = input("Лечение: ")
            
            record = Record(
                medical_card_id=medical_card_id,
                doctor_id=doctor_id,
                admission_date=admission_date,
                complaint=complaint,
                diagnosis=diagnosis,
                treatment=treatment
            )
            record.save()
            print("Запись добавлена в медкарту.")
        
        elif choice == "3":
            records = get_records_by_medical_card_id(medical_card_id)
            if not records:
                print("Нет записей для удаления.")
                continue
            print("\nВсе записи пациента:")
            for rec in records:
                doctor = get_doctor_by_id(rec.doctor_id)
                doctor_name = doctor.full_name if doctor else "Неизвестен"
                print(f"  ID: {rec.id} | {rec.admission_date} | Врач: {doctor_name}")
            
            admission_date = input("\nВведите дату приема для поиска записи: ")
            found = get_records_by_admission_date(medical_card_id, admission_date)
            
            if not found:
                print("Записи с такой датой не найдены.")
                continue
            
            print(f"\nНайдены записи на {admission_date}:")
            for r in found:
                doctor = get_doctor_by_id(r.doctor_id)
                doctor_name = doctor.full_name if doctor else "Неизвестен"
                print(f"  ID: {r.id} | Врач: {doctor_name} | Диагноз: {r.diagnosis}")
            
            try:
                record_id = int(input("\nВведите ID записи для удаления: "))
                record = get_record_by_id(record_id)
                if record and record.medical_card_id == medical_card_id:
                    confirm = input("Удалить запись? (да/нет): ")
                    if confirm.lower() == "да":
                        record.delete()
                        print("Запись удалена.")
                    else:
                        print("Удаление отменено.")
                else:
                    print("Запись не найдена.")
            except ValueError:
                print("Некорректный ввод.")
        
        elif choice == "4":
            records = get_records_by_medical_card_id(medical_card_id)
            if not records:
                print("Нет записей для редактирования.")
                continue
            
            print("\nВсе записи пациента:")
            for rec in records:
                doctor = get_doctor_by_id(rec.doctor_id)
                doctor_name = doctor.full_name if doctor else "Неизвестен"
                print(f"  ID: {rec.id} | {rec.admission_date} | Врач: {doctor_name}")
            
            admission_date = input("\nВведите дату приема для поиска записи: ")
            found = get_records_by_admission_date(medical_card_id, admission_date)
            
            if not found:
                print("Записи с такой датой не найдены.")
                continue
            
            print(f"\nНайдены записи на {admission_date}:")
            for r in found:
                doctor = get_doctor_by_id(r.doctor_id)
                doctor_name = doctor.full_name if doctor else "Неизвестен"
                print(f"  ID: {r.id} | Врач: {doctor_name} | Диагноз: {r.diagnosis or '-'}")
            
            try:
                record_id = int(input("\nВведите ID записи для редактирования: "))
                record = get_record_by_id(record_id)
                if record and record.medical_card_id == medical_card_id:
                    print("\n(Оставьте поле пустым, чтобы не менять)")
                    new_date = input(f"Новая дата приема [{record.admission_date}]: ")
                    if new_date:
                        record.admission_date = new_date
                    new_complaint = input(f"Новая жалоба: ")
                    if new_complaint:
                        record.complaint = new_complaint
                    new_diagnosis = input(f"Новый диагноз: ")
                    if new_diagnosis:
                        record.diagnosis = new_diagnosis
                    new_treatment = input(f"Новое лечение: ")
                    if new_treatment:
                        record.treatment = new_treatment
                    
                    record.save()
                    print("Запись обновлена.")
                else:
                    print("Запись не найдена.")
            except ValueError:
                print("Некорректный ввод.")
        
        elif choice == "0":
            break
        else:
            print("Неверный выбор.")