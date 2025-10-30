from PySide6.QtSql import QSqlDatabase, QSqlQuery

def create_connection():
    # Создаем соединение с базой данных SQLite
    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName("hospital.db")

    if not db.open():
        print("Не удалось подключиться к базе данных.")
        return False

    print("Соединение с базой данных успешно установлено.")
    return True

def create_doctors_table():
    # Создаем таблицу "Врачи"
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Doctors (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            last_name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT,
            category TEXT,
            experience TEXT,
            date_of_birth DATE
        )
    """):
        print(f"Ошибка при создании таблицы 'Doctors': {query.lastError().text()}")
        return False

    print("Таблица 'Doctors' успешно создана или уже существует.")
    return True

def create_areas_table():
    # Создаем таблицу "Участки"
    query = QSqlQuery()
    query.exec("""
        CREATE TABLE IF NOT EXISTS Areas (
            area_id INTEGER PRIMARY KEY AUTOINCREMENT,
            area_name TEXT NOT NULL,
            nurse_count INTEGER NOT NULL DEFAULT 0  -- Новый столбец
        )
    """)

    if not query.isActive():
        print(f"Ошибка при создании таблицы: {query.lastError().text()}")
        return False

    return True

def create_doctor_schedules_table():
    # Создаем таблицу "Расписание врачей"
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS DoctorSchedules (
            schedule_id INTEGER PRIMARY KEY AUTOINCREMENT,
            doctor_id INTEGER NOT NULL,
            area_id INTEGER NOT NULL,
            day_of_week TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            cabinet_number TEXT NOT NULL,
            FOREIGN KEY (doctor_id) REFERENCES Doctors (doctor_id),
            FOREIGN KEY (area_id) REFERENCES Areas (area_id)
        )
    """):
        print(f"Ошибка при создании таблицы 'DoctorSchedules': {query.lastError().text()}")
        return False

    print("Таблица 'DoctorSchedules' успешно создана или уже существует.")
    return True

def create_patients_table():
    # Создаем таблицу "Пациенты"
    query = QSqlQuery()
    if not query.exec("""
        CREATE TABLE IF NOT EXISTS Patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            last_name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            middle_name TEXT,
            gender TEXT NOT NULL,
            date_of_birth DATE NOT NULL,
            address TEXT NOT NULL,
            insurance_policy_number TEXT NOT NULL,
            registration_date DATE NOT NULL
        )
    """):
        print(f"Ошибка при создании таблицы 'Patients': {query.lastError().text()}")
        return False

    print("Таблица 'Patients' успешно создана или уже существует.")
    return True

def create_visits_table():
    # Создаем таблицу "Посещения"
    query = QSqlQuery()
    query.exec("""
        CREATE TABLE IF NOT EXISTS Visits (
            visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor_id INTEGER NOT NULL,
            visit_date DATE NOT NULL,
            complaints TEXT NOT NULL,
            preliminary_diagnosis TEXT NOT NULL,
            prescriptions TEXT NOT NULL,
            sick_leave_issued TEXT NOT NULL,
            sick_leave_duration TEXT NOT NULL,
            FOREIGN KEY (patient_id) REFERENCES Patients (patient_id),
            FOREIGN KEY (doctor_id) REFERENCES Doctors (doctor_id)
        )
    """)

    if not query.isActive():
        print(f"Ошибка при создании таблицы: {query.lastError().text()}")
        return False

    return True

def populate_areas_table():
    # Проверяем, есть ли уже данные в таблице
    query = QSqlQuery()
    if not query.exec("SELECT COUNT(*) FROM Areas"):
        print(f"Ошибка при проверке таблицы 'Areas': {query.lastError().text()}")
        return False

    if query.next() and query.value(0) > 0:
        print("Таблица 'Areas' уже заполнена. Пропускаем добавление данных.")
        return True  # Таблица уже заполнена, пропускаем

    # Пример данных для таблицы "Участки"
    areas = [
        ("Терапевтический участок", 3),  # Название участка и количество медсестёр
        ("Хирургический участок", 5),
        ("Педиатрический участок", 4),
        ("Кардиологический участок", 2),
        ("Неврологический участок", 3),
        ("Офтальмологический участок", 2),
        ("Стоматологический участок", 1),
        ("Гинекологический участок", 3),
        ("Урологический участок", 2),
        ("Онкологический участок", 4),
    ]

    # Начинаем транзакцию
    if not query.exec("BEGIN TRANSACTION"):
        print(f"Ошибка при начале транзакции: {query.lastError().text()}")
        return False

    # Вставляем данные в таблицу
    for area in areas:
        query.prepare("INSERT INTO Areas (area_name, nurse_count) VALUES (:area_name, :nurse_count)")
        query.bindValue(":area_name", area[0])  # Название участка
        query.bindValue(":nurse_count", area[1])  # Количество медсестёр
        if not query.exec():
            print(f"Ошибка при добавлении участка: {query.lastError().text()}")
            query.exec("ROLLBACK")  # Откатываем транзакцию в случае ошибки
            return False

    # Завершаем транзакцию
    if not query.exec("COMMIT"):
        print(f"Ошибка при завершении транзакции: {query.lastError().text()}")
        return False

    print("Таблица 'Areas' успешно заполнена.")
    return True
def setup_database():
    if not create_connection():
        return False

    if not create_doctors_table():
        return False

    if not create_areas_table():
        return False

    if not create_doctor_schedules_table():
        return False

    if not create_patients_table():
        return False

    if not create_visits_table():
        return False

    # Заполняем таблицу "Участки" данными
    if not populate_areas_table():
        return False

    return True

# Пример вызова setup_database() для тестирования
if __name__ == "__main__":
    if setup_database():
        print("База данных успешно настроена и заполнена.")
    else:
        print("Произошла ошибка при настройке базы данных.")