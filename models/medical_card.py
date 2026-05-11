from database.db_manager import get_connection
from models.patient import get_patients_by_name, get_patient_by_id
class Medical_card:
    def __init__(self, id=None, patient_id=None, creation_date=None):
        self.id = id
        self.patient_id  = patient_id
        self.creation_date = creation_date
    def save(self):
        """Добавляет новую медкарту или обновляет существующую"""
        conn = get_connection()
        cursor = conn.cursor()
        if self.id is None:
            cursor.execute("""
                INSERT INTO medical_cards (patient_id, creation_date)
                VALUES (?, ?)
            """, (self.patient_id, self.creation_date))
            self.id = cursor.lastrowid
        else:
            cursor.execute("""
                UPDATE medical_cards SET patient_id = ?, creation_date = ?
                WHERE id = ?
            """, (self.patient_id, self.creation_date, self.id))
        conn.commit()
        conn.close()
    def delete(self):
        """Удаляет медкарту"""
        if self.id is not None:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM medical_cards WHERE id = ?", (self.id,))
            conn.commit()
            conn.close()
# Вспомогательные функции
def get_all_medical_cards():
    """Возвращает все медкарты"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, patient_id, creation_date FROM medical_cards
    """)
    rows = cursor.fetchall()
    conn.close()
    return [
        Medical_card(
            id=row[0], patient_id=row[1], creation_date=row[2]
        )
        for row in rows
    ]
def get_medical_card_by_patient_id(patient_id):
    """Возвращает медкарту по ID пациента"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, patient_id, creation_date FROM medical_cards
        WHERE patient_id = ?
    """, (patient_id,))
    row = cursor.fetchone()
    conn.close() 
    if row:
        return Medical_card(
            id=row[0], patient_id=row[1], creation_date=row[2]
        )
    return None
def get_medical_cards_by_id(medical_card_id):
    """Возвращает медкарту по ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, patient_id, creation_date FROM medical_cards
        WHERE id = ?
    """, (medical_card_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Medical_card(
            id=row[0], patient_id=row[1], creation_date=row[2]
        )
    return None