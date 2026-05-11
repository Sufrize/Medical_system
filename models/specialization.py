from database.db_manager import get_connection
class Specialization:
    def __init__(self, id=None, name=None):
        self.id = id
        self.name = name
    def save(self):
        """Добавляет новую специализацию или обновляет существующую"""
        conn = get_connection()
        cursor = conn.cursor()
        if self.id is None:
            cursor.execute("""
                INSERT INTO specializations (name)
                VALUES (?)
            """, (self.name,))
            self.id = cursor.lastrowid
        else:
            cursor.execute("""
                UPDATE specializations SET name = ?
                WHERE id = ?
            """, (self.name, self.id))
        conn.commit()
        conn.close()
    def delete(self):
        """Удаляет специализацию"""
        if self.id is not None:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM specializations WHERE id = ?", (self.id,))
            conn.commit()
            conn.close()
# Вспомогательные функции
def get_all_specializations():
    """Возвращает все специализации"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name FROM specializations
    """)
    rows = cursor.fetchall()
    conn.close()
    return [
        Specialization(
            id=row[0], name=row[1]
        )
        for row in rows
    ]
def get_specialization_by_id(specialization_id):
    """Возвращает специализацию по ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name FROM specializations
        WHERE id = ?
    """, (specialization_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Specialization(
            id=row[0], name=row[1]
        )
    return None
def get_specialization_by_name(name):
    """Возвращает специализацию по имени"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name FROM specializations
        WHERE name LIKE ?
    """, (f'%{name}%',))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Specialization(
            id=row[0], name=row[1]
        )
    return None