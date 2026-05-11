from database.db_manager import get_connection
from models.specialization import get_specialization_by_id
class Doctor:
    def __init__(self, id=None, specialization_id=None, full_name=None, phone=None):
        self.id = id
        self.specialization_id  = specialization_id 
        self.full_name = full_name
        self.phone = phone
    def save(self):
        """Добавляет нового врача или обновляет существующего"""
        conn = get_connection()
        cursor = conn.cursor()
        if self.id is None:
            cursor.execute("""
                INSERT INTO doctors (specialization_id, full_name, phone)
                VALUES (?, ?, ?)
            """, (self.specialization_id, self.full_name, self.phone))
            self.id = cursor.lastrowid
        else:
            cursor.execute("""
                UPDATE doctors SET specialization_id = ?, full_name = ?, phone = ?
                WHERE id = ?
            """, (self.specialization_id, self.full_name, self.phone, self.id))
        conn.commit()
        conn.close()
    def delete(self):
        """Удаляет врача"""
        if self.id is not None:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM doctors WHERE id = ?", (self.id,))
            conn.commit()
            conn.close()
# Вспомогательные функции
def get_all_doctors():
    """Возвращает всех врачей"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, specialization_id, full_name, phone FROM doctors
    """)
    rows = cursor.fetchall()
    conn.close()
    return [
        Doctor(
            id=row[0], specialization_id=row[1], full_name=row[2], phone=row[3]
        )
        for row in rows
    ]
def get_doctor_by_id(doctor_id):
    """Возвращает врача по ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, specialization_id, full_name, phone FROM doctors
        WHERE id = ?
    """, (doctor_id,))
    row = cursor.fetchone()
    conn.close() 
    if row:
        return Doctor(
            id=row[0], specialization_id=row[1], full_name=row[2], phone=row[3]
        )
    return None
def get_doctors_by_name(full_name):
    """Возвращает врача по ФИО"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, specialization_id, full_name, phone FROM doctors
        WHERE full_name LIKE ?
    """, (f'%{full_name}%',))
    rows = cursor.fetchall()
    conn.close()
    return [
        Doctor(
            id=row[0], specialization_id=row[1], full_name=row[2], phone=row[3]
        ) 
        for row in rows
    ]
def select_doctor():
    """Поиск врача"""
    while True:
        full_name = input(f"\nВведите ФИО врача: ")
        found = get_doctors_by_name(full_name)
        if not found:
            print("Врачи с таким ФИО не найдены. Попробуйте снова.")
            continue
        print(f"\nНайдены врачи:")
        for p in found:
            spec = get_specialization_by_id(p.specialization_id)
            spec_name = spec.name if spec else "Не указана"
            print(f"  ID: {p.id}. {p.full_name} | {spec_name} |Телефон: {p.phone}")
        try:
            doctor_id = int(input(f"\nВведите ID врача: "))
            doctor = get_doctor_by_id(doctor_id)
            if doctor:
                return doctor
            else:
                print("Врач с таким ID не найден. Попробуйте снова.")
        except ValueError:
            print("Некорректный ввод ID. Попробуйте снова.")