import sqlite3
# Импорт имени файла базы данных из конфигурационного файла
from config import DB_NAME
# Функция для подключения к базе данных
def get_connection():
    # Возвращает объект соединения с указанной базой данных
    return sqlite3.connect(DB_NAME)
    # Функция инициализации базы данных: создаёт все таблицы, если они ещё не существуют
def initialize_db():
    # Устанавливаем соединение с базой
    conn = get_connection()
    # Получаем объект курсора для выполнения SQL-запросов
    cursor = conn.cursor()
    # Создание таблицы "Специализации" (например: хирург, стоматолог)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS specializations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Уникальный идентификатор
            name TEXT NOT NULL                     -- Название специализации
        )
    ''')
    # Создание таблицы "Пациенты"
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Уникальный идентификатор
            full_name TEXT NOT NULL,               -- ФИО пациента
            birth_date DATE,                       -- Дата рождения
            phone TEXT,                            -- Номер телефона
            address TEXT                           -- Адрес
        )
    ''')
    # Создание таблицы "Врачи"
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Уникальный идентификатор
            specialization_id INTEGER NOT NULL,    -- ID специализации (внешний ключ)
            full_name TEXT NOT NULL,               -- ФИО врача
            phone TEXT,                            -- Номер телефона
            FOREIGN KEY (specialization_id) REFERENCES specializations(id) -- Связь с таблицей специализаций
        )
    ''')
        # Создание таблицы "Медкарты"
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medical_cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Уникальный идентификатор
            patient_id INTEGER NOT NULL UNIQUE,    -- ID пациента (внешний ключ)
            creation_date DATE,                    -- Дата создания
            FOREIGN KEY (patient_id) REFERENCES patients(id) -- Связь с таблицей пациентов
        )
    ''')
        # Создание таблицы "Записи"
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Уникальный идентификатор
            medical_card_id INTEGER NOT NULL,      -- ID медкарты (внешний ключ)
            doctor_id INTEGER NOT NULL,            -- ID врача (внешний ключ)
            admission_date DATE NOT NULL,          -- Дата приема (записи)
            complaint TEXT,                        -- Жалоба пациента
            diagnosis TEXT,                        -- Диагноз
            treatment TEXT,                        -- Лечение
            FOREIGN KEY (medical_card_id) REFERENCES medical_cards(id), -- Связь с таблицей медкарт
            FOREIGN KEY (doctor_id) REFERENCES doctors(id) -- Связь с таблицей врачнй
        )
    ''')
    # Сохраняем изменения
    conn.commit()
    # Закрываем соединение с базой данных
    conn.close()