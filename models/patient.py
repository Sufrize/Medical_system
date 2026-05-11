from database.db_manager import get_connection
class Patient:
    def __init__(self, id=None, full_name=None, birth_date=None, phone=None, address=None):
        self.id = id
        self.full_name = full_name
        self.birth_date = birth_date
        self.phone = phone
        self.address = address
    def save(self):
        """Добавляет нового пациента или обновляет существующего"""
        conn = get_connection()
        cursor = conn.cursor()
        if self.id is None:
            cursor.execute("""
                INSERT INTO patients (full_name, birth_date, phone, address)
                VALUES (?, ?, ?, ?)
            """, (self.full_name, self.birth_date, self.phone, self.address))
            self.id = cursor.lastrowid
        else:
            cursor.execute("""
                UPDATE patients SET full_name = ?, birth_date = ?, phone = ?, address = ?
                WHERE id = ?
            """, (self.full_name, self.birth_date, self.phone, self.address, self.id))
        conn.commit()
        conn.close()
    def delete(self):
        """Удаляет пациента"""
        if self.id is not None:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM patients WHERE id = ?", (self.id,))
            conn.commit()
            conn.close()
# Вспомогательные функции
def get_all_patients():
    """Возвращает всех пациентов"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, full_name, birth_date, phone, address FROM patients
    """)
    rows = cursor.fetchall()
    conn.close()
    return [
        Patient(
            id=row[0], full_name=row[1], birth_date=row[2], phone=row[3], address=row[4]
        )
        for row in rows
    ]
def get_patient_by_id(patient_id):
    """Возвращает пациента по ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, full_name, birth_date, phone, address FROM patients
        WHERE id = ?
    """, (patient_id,))
    row = cursor.fetchone()
    conn.close() 
    if row:
        return Patient(
            id=row[0], full_name=row[1], birth_date=row[2], phone=row[3], address=row[4]
        )
    return None
def get_patients_by_name(full_name):
    """Возвращает пациента по ФИО"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, full_name, birth_date, phone, address FROM patients
        WHERE full_name LIKE ?
    """, (f'%{full_name}%',))
    rows = cursor.fetchall()
    conn.close()
    return [
        Patient(
            id=r[0], full_name=r[1], birth_date=r[2], phone=r[3], address=r[4]
        ) 
        for r in rows
    ]
def select_patient():
    """Поиск пациента"""
    while True:
        full_name = input(f"\nВведите ФИО пациента: ")
        found = get_patients_by_name(full_name)
        if not found:
            print("Пациенты с таким ФИО не найдены. Попробуйте снова.")
            continue
        print(f"\nНайдены пациенты:")
        for p in found:
            print(f"  ID: {p.id} | {p.full_name} | {p.birth_date} | {p.address}")
        try:
            patient_id = int(input(f"\nВведите ID пациента: "))
            patient = get_patient_by_id(patient_id)
            if patient:
                return patient
            else:
                print("Пациент с таким ID не найден.")
        except ValueError:
            print("Некорректный ввод ID.")