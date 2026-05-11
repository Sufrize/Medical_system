from database.db_manager import get_connection
class Record:
    def __init__(self, id=None, medical_card_id=None, doctor_id=None, admission_date=None, complaint=None, diagnosis=None, treatment=None):
        self.id = id
        self.medical_card_id = medical_card_id
        self.doctor_id = doctor_id
        self.admission_date = admission_date
        self.complaint = complaint
        self.diagnosis = diagnosis
        self.treatment = treatment
    def save(self):
        """Добавляет новую запись или обновляет существующую"""
        conn = get_connection()
        cursor = conn.cursor()
        if self.id is None:
            cursor.execute("""
                INSERT INTO records (medical_card_id, doctor_id, admission_date, complaint, diagnosis, treatment)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (self.medical_card_id, self.doctor_id, self.admission_date, self.complaint, self.diagnosis, self.treatment))
            self.id = cursor.lastrowid
        else:
            cursor.execute("""
                UPDATE records SET medical_card_id = ?, doctor_id = ?, admission_date = ?, complaint = ?, diagnosis = ?, treatment = ?
                WHERE id = ?
            """, (self.medical_card_id, self.doctor_id, self.admission_date, self.complaint, self.diagnosis, self.treatment, self.id))
        conn.commit()
        conn.close()
    def delete(self):
        """Удаляет запись"""
        if self.id is not None:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM records WHERE id = ?", (self.id,))
            conn.commit()
            conn.close()
# Вспомогательные функции
def get_records_by_medical_card_id(medical_card_id):
    """Возвращает все записи по ID медкарты"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, medical_card_id, doctor_id, admission_date, complaint, diagnosis, treatment FROM records
        WHERE medical_card_id = ?
    """, (medical_card_id,))
    rows = cursor.fetchall()
    conn.close()
    return [
        Record(
            id=row[0], medical_card_id=row[1], doctor_id=row[2], admission_date=row[3], complaint=row[4], diagnosis=row[5], treatment=row[6]
        )
        for row in rows
    ]
def get_record_by_id(record_id):
    """Возвращает запись по ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, medical_card_id, doctor_id, admission_date, complaint, diagnosis, treatment FROM records
        WHERE id = ?
    """, (record_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Record(
            id=row[0], medical_card_id=row[1], doctor_id=row[2], admission_date=row[3], complaint=row[4], diagnosis=row[5], treatment=row[6]
        )
    return None
def get_records_by_admission_date(medical_card_id, admission_date):
    """Возвращает запись по дате приема"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, medical_card_id, doctor_id, admission_date, complaint, diagnosis, treatment FROM records 
        WHERE medical_card_id=? AND admission_date=?
    ''', (medical_card_id, admission_date))
    rows = cursor.fetchall()
    conn.close()
    return [
        Record(
            id=row[0], medical_card_id=row[1], doctor_id=row[2], admission_date=row[3], complaint=row[4], diagnosis=row[5], treatment=row[6]
        )
        for row in rows
    ]