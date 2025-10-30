import sys

from PySide6 import QtWidgets
from PySide6.QtWidgets import QApplication, QMainWindow, QAbstractItemView, QMessageBox
from PySide6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery, QSqlQueryModel
from PySide6.QtCore import Qt, QTime, QDate
from PySide6.QtGui import QPalette, QColor

from database import setup_database
from ui_main import Ui_MainWindow  # Импорт интерфейса главного окна

from reg_mer import Ui_RegMerWindow  # Импорт интерфейса окна reg_mer
from red import Ui_RedMerWindow  # Импорт интерфейса окна red

from reg_mer2 import Ui_RegMerWindow2  # Импорт интерфейса окна reg_mer2
from red2 import Ui_RedMerWindow2  # Импорт интерфейса окна red2

from reg_mer3 import Ui_RegMerWindow3  # Импорт интерфейса окна reg_mer3
from red3 import Ui_RedMerWindow3  # Импорт интерфейса окна red3

from reg_mer4 import Ui_RegMerWindow4
from red4 import Ui_RedMerWindow4

from reg_mer5 import Ui_RegMerWindow5
from red5 import Ui_RedMerWindow5

from patient_card import Ui_Patient_card
from ui_doctor_patient import Ui_DoctorPatientWindow  # Импортируем сгенерированный класс

class DoctorPatientWindow(QMainWindow, Ui_DoctorPatientWindow):
    def __init__(self, doctor_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)  # Инициализация интерфейса
        self.doctor_id = doctor_id

        # Настройка модели для таблицы Doctor_PatientBd
        self.patients_model = QSqlQueryModel(self)
        self.patients_model.setQuery(f"""
            SELECT DISTINCT
                Patients.patient_id,
                Patients.last_name || ' ' || Patients.first_name AS patient_name
            FROM Visits
            JOIN Patients ON Visits.patient_id = Patients.patient_id
            WHERE Visits.doctor_id = {self.doctor_id}
        """)

        # Устанавливаем русские заголовки для столбцов
        self.patients_model.setHeaderData(0, Qt.Horizontal, "ID пациента")
        self.patients_model.setHeaderData(1, Qt.Horizontal, "Фамилия и имя пациента")

        # Устанавливаем модель для таблицы Doctor_PatientBd
        self.Doctor_PatientBd.setModel(self.patients_model)
        self.Doctor_PatientBd.resizeColumnsToContents()
        self.Doctor_PatientBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

class RedMerWindow5(QMainWindow, Ui_RedMerWindow5):
    def __init__(self, area_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.area_id = area_id
        self.parent = parent  # Сохраняем ссылку на родительское окно

        # Загружаем данные выбранного участка
        self.load_area_data()

        # Связываем кнопку SaveVisits5R с методом сохранения изменений
        self.SaveVisits5R.clicked.connect(self.save_area_changes)

    def load_area_data(self):
        # Загружаем данные участка из базы данных
        query = QSqlQuery()
        query.prepare("SELECT * FROM Areas WHERE area_id = :area_id")
        query.bindValue(":area_id", self.area_id)

        if query.exec() and query.next():
            self.area5R.setText(query.value("area_name"))
            self.nurse_count5R.setText(str(query.value("nurse_count")))  # Преобразуем в строку
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные участка: {query.lastError().text()}")

    def save_area_changes(self):
        # Получаем данные из полей ввода
        area_name = self.area5R.text()
        nurse_count = self.nurse_count5R.text()

        # Проверяем, что все обязательные поля заполнены
        if not area_name or not nurse_count:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для обновления данных участка
        query = QSqlQuery()
        query.prepare("""
            UPDATE Areas
            SET area_name = :area_name,
                nurse_count = :nurse_count
            WHERE area_id = :area_id
        """)
        query.bindValue(":area_name", area_name)
        query.bindValue(":nurse_count", nurse_count)
        query.bindValue(":area_id", self.area_id)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Данные участка успешно обновлены!")
            self.parent.areas_model.select()  # Обновляем модель таблицы AreasBd
            self.close()  # Закрываем окно после успешного обновления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить данные участка: {query.lastError().text()}")

class RegMerWindow5(QMainWindow, Ui_RegMerWindow5):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.parent = parent  # Сохраняем ссылку на родительское окно

        # Связываем кнопку SaveVisits5 с методом добавления участка
        self.SaveVisits5.clicked.connect(self.add_area)

    def add_area(self):
        # Получаем данные из полей ввода
        area_name = self.area5.text()
        nurse_count = self.nurse_count5.text()

        # Проверяем, что все обязательные поля заполнены
        if not area_name or not nurse_count:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для добавления нового участка
        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Areas (area_name, nurse_count)
            VALUES (:area_name, :nurse_count)
        """)
        query.bindValue(":area_name", area_name)
        query.bindValue(":nurse_count", nurse_count)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Участок успешно добавлен!")
            self.parent.areas_model.select()  # Обновляем модель таблицы AreasBd
            self.close()  # Закрываем окно после успешного добавления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить участок: {query.lastError().text()}")
class RedMerWindow4(QMainWindow, Ui_RedMerWindow4):
    def __init__(self, visit_id, patient_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.visit_id = visit_id
        self.patient_id = patient_id
        self.parent = parent  # Сохраняем ссылку на родительское окно

        # Загружаем данные в ComboBox для врачей
        self.load_doctors()

        # Загружаем данные выбранного посещения
        self.load_visit_data()

        # Связываем кнопку SaveVisits4R с методом сохранения изменений
        self.SaveVisits4R.clicked.connect(self.save_visit_changes)

    def load_doctors(self):
        # Загружаем список врачей из базы данных
        query = QSqlQuery()
        query.exec("SELECT doctor_id, last_name, first_name FROM Doctors")
        while query.next():
            doctor_id = query.value("doctor_id")
            last_name = query.value("last_name")
            first_name = query.value("first_name")
            self.doctor_id4R.addItem(f"{last_name} {first_name}", doctor_id)  # Добавляем врача в ComboBox

    def load_visit_data(self):
        # Загружаем данные посещения из базы данных
        query = QSqlQuery()
        query.prepare("""
            SELECT
                doctor_id,
                visit_date,
                complaints,
                preliminary_diagnosis,
                prescriptions,
                sick_leave_issued,
                sick_leave_duration
            FROM Visits
            WHERE visit_id = :visit_id
        """)
        query.bindValue(":visit_id", self.visit_id)

        if query.exec() and query.next():
            doctor_id = query.value("doctor_id")
            visit_date = query.value("visit_date")
            complaints = query.value("complaints")
            preliminary_diagnosis = query.value("preliminary_diagnosis")
            prescriptions = query.value("prescriptions")
            sick_leave_issued = query.value("sick_leave_issued")
            sick_leave_duration = query.value("sick_leave_duration")

            # Устанавливаем значения в поля
            self.doctor_id4R.setCurrentIndex(self.doctor_id4R.findData(doctor_id))
            self.visit_date4R.setDate(QDate.fromString(visit_date, "yyyy-MM-dd"))
            self.complaints4R.setText(complaints)
            self.preliminary_diagnosis4R.setText(preliminary_diagnosis)
            self.prescriptions4R.setText(prescriptions)
            self.sick_leave_issued4R.setCurrentText(sick_leave_issued)
            self.sick_leave_duration4R.setText(sick_leave_duration)
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные посещения: {query.lastError().text()}")

    def save_visit_changes(self):
        # Получаем данные из полей ввода
        doctor_id = self.doctor_id4R.currentData()  # Получаем ID врача
        visit_date = self.visit_date4R.date().toString("yyyy-MM-dd")  # Преобразуем QDate в строку
        complaints = self.complaints4R.text()
        preliminary_diagnosis = self.preliminary_diagnosis4R.text()
        prescriptions = self.prescriptions4R.text()
        sick_leave_issued = self.sick_leave_issued4R.currentText()
        sick_leave_duration = self.sick_leave_duration4R.text()

        # Проверяем, что все обязательные поля заполнены
        if not doctor_id or not visit_date or not complaints or not preliminary_diagnosis or not prescriptions or not sick_leave_issued:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для обновления данных посещения
        query = QSqlQuery()
        query.prepare("""
            UPDATE Visits
            SET doctor_id = :doctor_id,
                visit_date = :visit_date,
                complaints = :complaints,
                preliminary_diagnosis = :preliminary_diagnosis,
                prescriptions = :prescriptions,
                sick_leave_issued = :sick_leave_issued,
                sick_leave_duration = :sick_leave_duration
            WHERE visit_id = :visit_id
        """)
        query.bindValue(":doctor_id", doctor_id)
        query.bindValue(":visit_date", visit_date)
        query.bindValue(":complaints", complaints)
        query.bindValue(":preliminary_diagnosis", preliminary_diagnosis)
        query.bindValue(":prescriptions", prescriptions)
        query.bindValue(":sick_leave_issued", sick_leave_issued)
        query.bindValue(":sick_leave_duration", sick_leave_duration)
        query.bindValue(":visit_id", self.visit_id)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Данные посещения успешно обновлены!")
            self.parent.visits_model.setQuery(self.parent.visits_model.query().lastQuery())
            self.close()  # Закрываем окно после успешного обновления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить данные посещения: {query.lastError().text()}")
class RegMerWindow4(QMainWindow, Ui_RegMerWindow4):
    def __init__(self, patient_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.patient_id = patient_id
        self.parent = parent  # Сохраняем ссылку на родительское окно

        # Загружаем данные в ComboBox для врачей
        self.load_doctors()

        # Связываем кнопку SaveVisits4 с методом добавления визита
        self.SaveVisits4.clicked.connect(self.add_visit)

    def load_doctors(self):
        # Загружаем список врачей из базы данных
        query = QSqlQuery()
        query.exec("SELECT doctor_id, last_name, first_name FROM Doctors")
        while query.next():
            doctor_id = query.value("doctor_id")
            last_name = query.value("last_name")
            first_name = query.value("first_name")
            self.doctor_id4.addItem(f"{last_name} {first_name}", doctor_id)  # Добавляем врача в ComboBox

    def add_visit(self):
        # Получаем данные из полей ввода
        doctor_id = self.doctor_id4.currentData()  # Получаем ID врача
        visit_date = self.visit_date4.date().toString("yyyy-MM-dd")  # Преобразуем QDate в строку
        complaints = self.complaints4.text()
        preliminary_diagnosis = self.preliminary_diagnosis4.text()
        prescriptions = self.prescriptions4.text()
        sick_leave_issued = self.sick_leave_issued4.currentText()
        sick_leave_duration = self.sick_leave_duration4.text()

        # Проверяем, что все обязательные поля заполнены
        if not doctor_id or not visit_date or not complaints or not preliminary_diagnosis or not prescriptions or not sick_leave_issued:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для добавления нового визита
        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Visits (patient_id, doctor_id, visit_date, complaints, preliminary_diagnosis, prescriptions, sick_leave_issued, sick_leave_duration)
            VALUES (:patient_id, :doctor_id, :visit_date, :complaints, :preliminary_diagnosis, :prescriptions, :sick_leave_issued, :sick_leave_duration)
        """)
        query.bindValue(":patient_id", self.patient_id)
        query.bindValue(":doctor_id", doctor_id)
        query.bindValue(":visit_date", visit_date)
        query.bindValue(":complaints", complaints)
        query.bindValue(":preliminary_diagnosis", preliminary_diagnosis)
        query.bindValue(":prescriptions", prescriptions)
        query.bindValue(":sick_leave_issued", sick_leave_issued)
        query.bindValue(":sick_leave_duration", sick_leave_duration)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Визит успешно добавлен!")
            self.parent.visits_model.setQuery(self.parent.visits_model.query().lastQuery())
            self.close()  # Закрываем окно после успешного добавления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить визит: {query.lastError().text()}")
class PatientCardWindow(QMainWindow, Ui_Patient_card):
    def __init__(self, patient_id, last_name, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.patient_id = patient_id

        # Устанавливаем фамилию пациента в Label
        self.name_patient.setText(last_name)

        # Настройка модели для таблицы VisitsBd с использованием JOIN
        self.visits_model = QSqlQueryModel(self)
        self.visits_model.setQuery(f"""
            SELECT
                Visits.visit_id,
                Patients.last_name || ' ' || Patients.first_name AS patient_name,
                Doctors.last_name || ' ' || Doctors.first_name AS doctor_name,
                Visits.visit_date,
                Visits.complaints,
                Visits.preliminary_diagnosis,
                Visits.prescriptions,
                Visits.sick_leave_issued,
                Visits.sick_leave_duration
            FROM Visits
            JOIN Patients ON Visits.patient_id = Patients.patient_id
            JOIN Doctors ON Visits.doctor_id = Doctors.doctor_id
            WHERE Visits.patient_id = {self.patient_id}
        """)

        # Устанавливаем русские заголовки для столбцов
        self.visits_model.setHeaderData(0, Qt.Horizontal, "ID визита")
        self.visits_model.setHeaderData(1, Qt.Horizontal, "Пациент")
        self.visits_model.setHeaderData(2, Qt.Horizontal, "Врач")
        self.visits_model.setHeaderData(3, Qt.Horizontal, "Дата визита")
        self.visits_model.setHeaderData(4, Qt.Horizontal, "Жалобы")
        self.visits_model.setHeaderData(5, Qt.Horizontal, "Предварительный диагноз")
        self.visits_model.setHeaderData(6, Qt.Horizontal, "Назначения")
        self.visits_model.setHeaderData(7, Qt.Horizontal, "Выдан больничный")
        self.visits_model.setHeaderData(8, Qt.Horizontal, "Длительность больничного")

        self.VisitsBd.setModel(self.visits_model)
        self.VisitsBd.resizeColumnsToContents()
        self.VisitsBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Устанавливаем модель для таблицы VisitsBd
        self.VisitsBd.setModel(self.visits_model)
        self.VisitsBd.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Запрещаем редактирование

        # Связываем кнопку RegVisits с открытием окна RegMerWindow4
        self.RegVisits.clicked.connect(self.open_reg_mer4_window)

        # Связываем кнопку RedVisits с открытием окна RedMerWindow4
        self.RedVisits.clicked.connect(self.open_red_mer4_window)

        # Связываем кнопку DelVisits с методом удаления посещения
        self.DelVisits.clicked.connect(self.delete_visit)

    def open_reg_mer4_window(self):
        # Создаем и показываем окно для добавления визита
        self.reg_mer4_window = RegMerWindow4(self.patient_id, self)
        self.reg_mer4_window.show()

    def open_red_mer4_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.VisitsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите посещение для редактирования.")
            return

        # Получаем ID посещения из выбранной строки
        visit_id = self.visits_model.data(self.visits_model.index(selected_row, 0))

        # Создаем и показываем окно редактирования
        self.red_mer4_window = RedMerWindow4(visit_id, self.patient_id, self)
        self.red_mer4_window.show()

    def delete_visit(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.VisitsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите посещение для удаления.")
            return

        # Получаем ID посещения из выбранной строки
        visit_id = self.visits_model.data(self.visits_model.index(selected_row, 0))

        # Подтверждение удаления
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить это посещение?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirm == QMessageBox.No:
            return

        # Удаляем посещение из базы данных
        query = QSqlQuery()
        query.prepare("DELETE FROM Visits WHERE visit_id = :visit_id")
        query.bindValue(":visit_id", visit_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Посещение успешно удалено!")
            self.visits_model.setQuery(self.visits_model.query().lastQuery())  # Обновляем модель
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось удалить посещение: {query.lastError().text()}")



class RedMerWindow3(QMainWindow, Ui_RedMerWindow3):
    def __init__(self, patient_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.patient_id = patient_id

        # Загружаем данные выбранного пациента
        self.load_patient_data()

        # Связываем кнопку SavePatients3R с методом сохранения изменений
        self.SavePatients3R.clicked.connect(self.save_patient_changes)

    def load_patient_data(self):
        # Загружаем данные пациента из базы данных
        query = QSqlQuery()
        query.prepare("SELECT * FROM Patients WHERE patient_id = :patient_id")
        query.bindValue(":patient_id", self.patient_id)

        if query.exec() and query.next():
            self.last_name3R.setText(query.value("last_name"))
            self.first_name3R.setText(query.value("first_name"))
            self.middle_name3R.setText(query.value("middle_name"))
            self.gender3R.setCurrentText(query.value("gender"))
            self.date_of_birth3R.setDate(QDate.fromString(query.value("date_of_birth"), "yyyy-MM-dd"))
            self.address3R.setText(query.value("address"))
            self.insurance_policy_number3R.setText(query.value("insurance_policy_number"))
            self.registration_date3R.setDate(QDate.fromString(query.value("registration_date"), "yyyy-MM-dd"))
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные пациента: {query.lastError().text()}")

    def save_patient_changes(self):
        # Получаем данные из полей ввода
        last_name = self.last_name3R.text()
        first_name = self.first_name3R.text()
        middle_name = self.middle_name3R.text()
        gender = self.gender3R.currentText()
        date_of_birth = self.date_of_birth3R.date().toString("yyyy-MM-dd")
        address = self.address3R.text()
        insurance_policy_number = self.insurance_policy_number3R.text()
        registration_date = self.registration_date3R.date().toString("yyyy-MM-dd")

        # Проверяем, что все обязательные поля заполнены
        if not last_name or not first_name or not gender or not date_of_birth or not address or not insurance_policy_number or not registration_date:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для обновления данных пациента
        query = QSqlQuery()
        query.prepare("""
            UPDATE Patients
            SET last_name = :last_name,
                first_name = :first_name,
                middle_name = :middle_name,
                gender = :gender,
                date_of_birth = :date_of_birth,
                address = :address,
                insurance_policy_number = :insurance_policy_number,
                registration_date = :registration_date
            WHERE patient_id = :patient_id
        """)
        query.bindValue(":last_name", last_name)
        query.bindValue(":first_name", first_name)
        query.bindValue(":middle_name", middle_name)
        query.bindValue(":gender", gender)
        query.bindValue(":date_of_birth", date_of_birth)
        query.bindValue(":address", address)
        query.bindValue(":insurance_policy_number", insurance_policy_number)
        query.bindValue(":registration_date", registration_date)
        query.bindValue(":patient_id", self.patient_id)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Данные пациента успешно обновлены!")
            self.parent().patients_model.select()  # Обновляем модель таблицы PatientsBd
            self.close()  # Закрываем окно после успешного обновления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить данные пациента: {query.lastError().text()}")

class RegMerWindow3(QMainWindow, Ui_RegMerWindow3):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # Связываем кнопку SavePatients3 с методом добавления пациента
        self.SavePatients3.clicked.connect(self.add_patient)

    def add_patient(self):
        # Получаем данные из полей ввода
        last_name = self.last_name3.text()
        first_name = self.first_name3.text()
        middle_name = self.middle_name3.text()
        gender = self.gender3.currentText()
        date_of_birth = self.date_of_birth3.date().toString("yyyy-MM-dd")
        address = self.address3.text()
        insurance_policy_number = self.insurance_policy_number3.text()
        registration_date = self.registration_date3.text()

        # Проверяем, что все обязательные поля заполнены
        if not last_name or not first_name or not gender or not date_of_birth or not address or not insurance_policy_number or not registration_date:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для добавления нового пациента
        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Patients (last_name, first_name, middle_name, gender, date_of_birth, address, insurance_policy_number, registration_date)
            VALUES (:last_name, :first_name, :middle_name, :gender, :date_of_birth, :address, :insurance_policy_number, :registration_date)
        """)
        query.bindValue(":last_name", last_name)
        query.bindValue(":first_name", first_name)
        query.bindValue(":middle_name", middle_name)
        query.bindValue(":gender", gender)
        query.bindValue(":date_of_birth", date_of_birth)
        query.bindValue(":address", address)
        query.bindValue(":insurance_policy_number", insurance_policy_number)
        query.bindValue(":registration_date", registration_date)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Пациент успешно добавлен!")
            self.parent().patients_model.select()  # Обновляем модель таблицы PatientsBd
            self.close()  # Закрываем окно после успешного добавления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить пациента: {query.lastError().text()}")

class RedMerWindow2(QMainWindow, Ui_RedMerWindow2):
    def __init__(self, schedule_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.schedule_id = schedule_id

        # Загружаем данные в ComboBox для врачей и участков
        self.load_doctors()
        self.load_areas()

        # Загружаем данные выбранного расписания
        self.load_schedule_data()

        # Связываем кнопку SaveDoctorSchedulesR с методом сохранения изменений
        self.SaveDoctorSchedulesR.clicked.connect(self.save_schedule_changes)

    def load_doctors(self):
        # Загружаем список врачей из базы данных
        query = QSqlQuery()
        query.exec("SELECT doctor_id, last_name, first_name FROM Doctors")
        while query.next():
            doctor_id = query.value("doctor_id")
            last_name = query.value("last_name")
            first_name = query.value("first_name")
            self.doctor_id2R.addItem(f"{last_name} {first_name}", doctor_id)  # Добавляем врача в ComboBox

    def load_areas(self):
        # Загружаем список участков из базы данных
        query = QSqlQuery()
        query.exec("SELECT area_id, area_name FROM Areas")
        while query.next():
            area_id = query.value("area_id")
            area_name = query.value("area_name")
            self.area_id2R.addItem(area_name, area_id)  # Добавляем участок в ComboBox

    def load_schedule_data(self):
        # Загружаем данные выбранного расписания из базы данных
        query = QSqlQuery()
        query.prepare("""
            SELECT
                DoctorSchedules.doctor_id,
                DoctorSchedules.area_id,
                DoctorSchedules.day_of_week,
                DoctorSchedules.start_time,
                DoctorSchedules.end_time,
                DoctorSchedules.cabinet_number
            FROM DoctorSchedules
            WHERE schedule_id = :schedule_id
        """)
        query.bindValue(":schedule_id", self.schedule_id)

        if query.exec() and query.next():
            doctor_id = query.value("doctor_id")
            area_id = query.value("area_id")
            day_of_week = query.value("day_of_week")
            start_time = query.value("start_time")
            end_time = query.value("end_time")
            cabinet_number = query.value("cabinet_number")

            # Устанавливаем значения в ComboBox и другие поля
            self.doctor_id2R.setCurrentIndex(self.doctor_id2R.findData(doctor_id))
            self.area_id2R.setCurrentIndex(self.area_id2R.findData(area_id))
            self.day_of_week2R.setCurrentText(day_of_week)
            self.start_time2R.setTime(QTime.fromString(start_time, "HH:mm"))
            self.end_time2R.setTime(QTime.fromString(end_time, "HH:mm"))
            self.cabinet_number2R.setText(cabinet_number)
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные расписания: {query.lastError().text()}")

    def save_schedule_changes(self):
        # Получаем данные из полей ввода
        doctor_id = self.doctor_id2R.currentData()  # Получаем ID врача
        area_id = self.area_id2R.currentData()  # Получаем ID участка
        day_of_week = self.day_of_week2R.currentText()
        start_time = self.start_time2R.time().toString("HH:mm")
        end_time = self.end_time2R.time().toString("HH:mm")
        cabinet_number = self.cabinet_number2R.text()

        # Проверяем, что все обязательные поля заполнены
        if not doctor_id or not area_id or not day_of_week or not start_time or not end_time or not cabinet_number:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для обновления данных расписания
        query = QSqlQuery()
        query.prepare("""
            UPDATE DoctorSchedules
            SET doctor_id = :doctor_id,
                area_id = :area_id,
                day_of_week = :day_of_week,
                start_time = :start_time,
                end_time = :end_time,
                cabinet_number = :cabinet_number
            WHERE schedule_id = :schedule_id
        """)
        query.bindValue(":doctor_id", doctor_id)
        query.bindValue(":area_id", area_id)
        query.bindValue(":day_of_week", day_of_week)
        query.bindValue(":start_time", start_time)
        query.bindValue(":end_time", end_time)
        query.bindValue(":cabinet_number", cabinet_number)
        query.bindValue(":schedule_id", self.schedule_id)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Расписание успешно обновлено!")
            self.parent().schedules_model.setQuery(
                self.parent().schedules_model.query().lastQuery())  # Обновляем модель
            self.close()  # Закрываем окно после успешного обновления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить расписание: {query.lastError().text()}")

class RegMerWindow2(QMainWindow, Ui_RegMerWindow2):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # Загружаем данные в ComboBox для врачей и участков
        self.load_doctors()
        self.load_areas()

        # Связываем кнопку SaveDoctorSchedules с методом добавления расписания
        self.SaveDoctorSchedules.clicked.connect(self.add_schedule)

    def load_doctors(self):
        # Загружаем список врачей из базы данных
        query = QSqlQuery()
        query.exec("SELECT doctor_id, last_name, first_name FROM Doctors")
        while query.next():
            doctor_id = query.value("doctor_id")
            last_name = query.value("last_name")
            first_name = query.value("first_name")
            self.doctor_id2.addItem(f"{last_name} {first_name}", doctor_id)  # Добавляем врача в ComboBox

    def load_areas(self):
        # Загружаем список участков из базы данных
        query = QSqlQuery()
        query.exec("SELECT area_id, area_name FROM Areas")
        while query.next():
            area_id = query.value("area_id")
            area_name = query.value("area_name")
            self.area_id2.addItem(area_name, area_id)  # Добавляем участок в ComboBox

    def add_schedule(self):
        # Получаем данные из полей ввода
        doctor_id = self.doctor_id2.currentData()  # Получаем ID врача
        area_id = self.area_id2.currentData()  # Получаем ID участка
        day_of_week = self.day_of_week2.currentText()
        start_time = self.start_time2.time().toString("HH:mm")
        end_time = self.end_time2.time().toString("HH:mm")
        cabinet_number = self.cabinet_number2.text()

        # Проверяем, что все обязательные поля заполнены
        if not doctor_id or not area_id or not day_of_week or not start_time or not end_time or not cabinet_number:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля.")
            return

        # Создаем SQL-запрос для добавления нового расписания
        query = QSqlQuery()
        query.prepare("""
            INSERT INTO DoctorSchedules (doctor_id, area_id, day_of_week, start_time, end_time, cabinet_number)
            VALUES (:doctor_id, :area_id, :day_of_week, :start_time, :end_time, :cabinet_number)
        """)
        query.bindValue(":doctor_id", doctor_id)
        query.bindValue(":area_id", area_id)
        query.bindValue(":day_of_week", day_of_week)
        query.bindValue(":start_time", start_time)
        query.bindValue(":end_time", end_time)
        query.bindValue(":cabinet_number", cabinet_number)


        if query.exec():
            QMessageBox.information(self, "Успех", "Расписание успешно добавлено!")
            self.parent().schedules_model.setQuery(
                self.parent().schedules_model.query().lastQuery())  # Обновляем модель
            self.close()  # Закрываем окно после успешного добавления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить расписание: {query.lastError().text()}")

class RegMerWindow(QMainWindow, Ui_RegMerWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # Связываем кнопку SaveDoctor с методом добавления врача
        self.SaveDoctor.clicked.connect(self.add_doctor)

    def add_doctor(self):
        # Получаем данные из полей ввода
        last_name = self.last_name.text()
        first_name = self.first_name.text()
        middle_name = self.middle_name.text()
        category = self.category.text()
        experience = self.experience.text()
        date_of_birth = self.date_of_birth.text()

        # Проверяем, что все обязательные поля заполнены
        if not last_name or not first_name or not date_of_birth:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля: Фамилия, Имя, Дата рождения.")
            return

        # Создаем SQL-запрос для добавления нового врача
        query = QSqlQuery()
        query.prepare("""
            INSERT INTO Doctors (last_name, first_name, middle_name, category, experience, date_of_birth)
            VALUES (:last_name, :first_name, :middle_name, :category, :experience, :date_of_birth)
        """)
        query.bindValue(":last_name", last_name)
        query.bindValue(":first_name", first_name)
        query.bindValue(":middle_name", middle_name)
        query.bindValue(":category", category)
        query.bindValue(":experience", experience)
        query.bindValue(":date_of_birth", date_of_birth)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Врач успешно добавлен!")
            self.parent().model.select()  # Обновляем модель таблицы DoctorsBd
            self.close()  # Закрываем окно после успешного добавления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось добавить врача: {query.lastError().text()}")

class RedMerWindow(QMainWindow, Ui_RedMerWindow):
    def __init__(self, doctor_id, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.doctor_id = doctor_id

        # Загружаем данные выбранного врача
        self.load_doctor_data()

        # Связываем кнопку SaveDoctorR с методом сохранения изменений
        self.SaveDoctorR.clicked.connect(self.save_doctor_changes)

    def load_doctor_data(self):
        # Загружаем данные врача из базы данных
        query = QSqlQuery()
        query.prepare("SELECT * FROM Doctors WHERE doctor_id = :doctor_id")
        query.bindValue(":doctor_id", self.doctor_id)

        if query.exec() and query.next():
            self.last_nameR.setText(query.value("last_name"))
            self.first_nameR.setText(query.value("first_name"))
            self.middle_nameR.setText(query.value("middle_name"))
            self.categoryR.setText(query.value("category"))
            self.experienceR.setText(str(query.value("experience")))  # Преобразуем в строку

            # Преобразуем строку даты в QDate
            date_of_birth_str = query.value("date_of_birth")
            date_of_birth = QDate.fromString(date_of_birth_str, "yyyy-MM-dd")  # Формат даты
            self.date_of_birthR.setDate(date_of_birth)  # Устанавливаем дату
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить данные врача: {query.lastError().text()}")

    def save_doctor_changes(self):
        # Получаем данные из полей ввода
        last_name = self.last_nameR.text()
        first_name = self.first_nameR.text()
        middle_name = self.middle_nameR.text()
        category = self.categoryR.text()
        experience = self.experienceR.text()
        date_of_birth = self.date_of_birthR.date().toString("yyyy-MM-dd")  # Преобразуем QDate в строку

        # Проверяем, что все обязательные поля заполнены
        if not last_name or not first_name or not date_of_birth:
            QMessageBox.warning(self, "Ошибка", "Заполните все обязательные поля: Фамилия, Имя, Дата рождения.")
            return

        # Создаем SQL-запрос для обновления данных врача
        query = QSqlQuery()
        query.prepare("""
            UPDATE Doctors
            SET last_name = :last_name,
                first_name = :first_name,
                middle_name = :middle_name,
                category = :category,
                experience = :experience,
                date_of_birth = :date_of_birth
            WHERE doctor_id = :doctor_id
        """)
        query.bindValue(":last_name", last_name)
        query.bindValue(":first_name", first_name)
        query.bindValue(":middle_name", middle_name)
        query.bindValue(":category", category)
        query.bindValue(":experience", experience)
        query.bindValue(":date_of_birth", date_of_birth)
        query.bindValue(":doctor_id", self.doctor_id)

        # Выполняем запрос
        if query.exec():
            QMessageBox.information(self, "Успех", "Данные врача успешно обновлены!")
            self.parent().model.select()  # Обновляем модель таблицы DoctorsBd
            self.close()  # Закрываем окно после успешного обновления
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось обновить данные врача: {query.lastError().text()}")

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # Настройка базы данных
        if not setup_database():
            QMessageBox.critical(self, "Ошибка", "Не удалось настроить базу данных.")
            sys.exit(1)

        print(hasattr(self, "RegAreas"))  # Должно быть True
        print(hasattr(self, "RedAreas"))  # Должно быть True
        print(hasattr(self, "DelAreas"))  # Должно быть True

        # Настройка интерфейса
        self.setup_ui()
        self.KarPatients.clicked.connect(self.open_patient_card_window)
        self.DocPatients.clicked.connect(self.open_doctor_patient_window)

    def open_doctor_patient_window(self):
        # Получаем индекс выбранной строки в таблице DoctorsBd
        selected_row = self.DoctorsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите врача для просмотра пациентов.")
            return

        # Получаем ID врача из выбранной строки
        doctor_id = self.model.record(selected_row).value("doctor_id")

        # Создаем и показываем окно Doctor_Patient, передавая ID врача
        self.doctor_patient_window = DoctorPatientWindow(doctor_id, self)
        self.doctor_patient_window.show()
    def open_patient_card_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.PatientsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите пациента для просмотра карты.")
            return

        # Получаем ID и фамилию пациента из выбранной строки
        patient_id = self.patients_model.record(selected_row).value("patient_id")
        last_name = self.patients_model.record(selected_row).value("last_name")

        # Создаем и показываем окно карты пациента, передавая ID и фамилию
        self.patient_card_window = PatientCardWindow(patient_id, last_name, self)
        self.patient_card_window.show()
    def setup_ui(self):
        # Настройка интерфейса
        self.setupUi(self)  # Используем метод setupUi из сгенерированного кода
        # Связываем кнопку RegDoctors с открытием нового окна
        self.RegDoctors.clicked.connect(self.open_reg_mer_window)
        # Связываем кнопку DeletDoctor с методом удаления врача
        self.DeletDoctor.clicked.connect(self.delete_doctor)
        # Связываем кнопку RedDoctors с методом редактирования врача
        self.RedDoctors.clicked.connect(self.open_red_mer_window)

        # Настройка базы данных
        if not self.setup_database():
            sys.exit(1)

        # Настройка модели для таблицы DoctorsBd
        self.model = QSqlTableModel(self)
        self.model.setTable("Doctors")
        self.model.select()

        # Устанавливаем русские заголовки для столбцов
        self.model.setHeaderData(0, Qt.Horizontal, "ID врача")
        self.model.setHeaderData(1, Qt.Horizontal, "Фамилия")
        self.model.setHeaderData(2, Qt.Horizontal, "Имя")
        self.model.setHeaderData(3, Qt.Horizontal, "Отчество")
        self.model.setHeaderData(4, Qt.Horizontal, "Категория")
        self.model.setHeaderData(5, Qt.Horizontal, "Стаж")
        self.model.setHeaderData(6, Qt.Horizontal, "Дата рождения")

        self.DoctorsBd.setModel(self.model)
        self.DoctorsBd.resizeColumnsToContents()
        self.DoctorsBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Устанавливаем модель для таблицы DoctorsBd
        self.DoctorsBd.setModel(self.model)
        self.DoctorsBd.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Запрещаем редактирование

        # Настройка модели для таблицы AreasBd
        self.areas_model = QSqlTableModel(self)
        self.areas_model.setTable("Areas")
        self.areas_model.select()

        self.RegAreas.clicked.connect(self.open_reg_mer5_window)
        self.RedAreas.clicked.connect(self.open_red_mer5_window)
        self.DelAreas.clicked.connect(self.delete_area)
        # Устанавливаем русские заголовки для столбцов
        self.areas_model.setHeaderData(0, Qt.Horizontal, "ID участка")
        self.areas_model.setHeaderData(1, Qt.Horizontal, "Название участка")
        self.areas_model.setHeaderData(2, Qt.Horizontal, "Количество медсестёр")

        self.AreasBd.setModel(self.areas_model)
        self.AreasBd.resizeColumnsToContents()
        self.AreasBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Устанавливаем модель для таблицы AreasBd
        self.AreasBd.setModel(self.areas_model)
        self.AreasBd.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Запрещаем редактирование

        # Выводим данные в консоль для проверки
        for row in range(self.areas_model.rowCount()):
            area_id = self.areas_model.record(row).value("area_id")
            area_name = self.areas_model.record(row).value("area_name")
            print(f"Участок: ID={area_id}, Название={area_name}")

        # Настройка модели для таблицы DoctorSchedulesBd с использованием JOIN
        self.schedules_model = QSqlQueryModel(self)
        self.schedules_model.setQuery("""
            SELECT
                DoctorSchedules.schedule_id,
                Doctors.last_name || ' ' || Doctors.first_name AS doctor_name,
                Areas.area_name,
                DoctorSchedules.day_of_week,
                DoctorSchedules.start_time,
                DoctorSchedules.end_time,
                DoctorSchedules.cabinet_number
            FROM DoctorSchedules
            JOIN Doctors ON DoctorSchedules.doctor_id = Doctors.doctor_id
            JOIN Areas ON DoctorSchedules.area_id = Areas.area_id
        """)

        # Устанавливаем русские заголовки для столбцов
        self.schedules_model.setHeaderData(0, Qt.Horizontal, "ID расписания")
        self.schedules_model.setHeaderData(1, Qt.Horizontal, "Врач")
        self.schedules_model.setHeaderData(2, Qt.Horizontal, "Участок")
        self.schedules_model.setHeaderData(3, Qt.Horizontal, "День недели")
        self.schedules_model.setHeaderData(4, Qt.Horizontal, "Время начала")
        self.schedules_model.setHeaderData(5, Qt.Horizontal, "Время окончания")
        self.schedules_model.setHeaderData(6, Qt.Horizontal, "Номер кабинета")

        self.DoctorSchedulesBd.setModel(self.schedules_model)
        self.DoctorSchedulesBd.resizeColumnsToContents()
        self.DoctorSchedulesBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Устанавливаем модель для таблицы DoctorSchedulesBd
        self.DoctorSchedulesBd.setModel(self.schedules_model)
        self.DoctorSchedulesBd.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Запрещаем редактирование


        # Связываем кнопку RegDoctorSchedules с открытием нового окна
        self.RegDoctorSchedules.clicked.connect(self.open_reg_mer2_window)

        # Связываем кнопку RedDoctorSchedules с открытием нового окна
        self.RedDoctorSchedules.clicked.connect(self.open_red_mer2_window)

        # Связываем кнопку DelDoctorSchedules с методом удаления расписания
        self.DelDoctorSchedules.clicked.connect(self.delete_schedule)

        # Настройка модели для таблицы "Пациенты"
        self.patients_model = QSqlTableModel(self)
        self.patients_model.setTable("Patients")
        self.patients_model.select()

        # Устанавливаем русские заголовки для столбцов
        self.patients_model.setHeaderData(0, Qt.Horizontal, "ID пациента")
        self.patients_model.setHeaderData(1, Qt.Horizontal, "Фамилия")
        self.patients_model.setHeaderData(2, Qt.Horizontal, "Имя")
        self.patients_model.setHeaderData(3, Qt.Horizontal, "Отчество")
        self.patients_model.setHeaderData(4, Qt.Horizontal, "Пол")
        self.patients_model.setHeaderData(5, Qt.Horizontal, "Дата рождения")
        self.patients_model.setHeaderData(6, Qt.Horizontal, "Адрес")
        self.patients_model.setHeaderData(7, Qt.Horizontal, "Номер полиса")
        self.patients_model.setHeaderData(8, Qt.Horizontal, "Дата регистрации")

        self.PatientsBd.setModel(self.patients_model)
        self.PatientsBd.resizeColumnsToContents()
        self.PatientsBd.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Устанавливаем модель для таблицы PatientsBd
        self.PatientsBd.setModel(self.patients_model)
        self.PatientsBd.setEditTriggers(QAbstractItemView.NoEditTriggers)  # Запрещаем редактирование

        # Связываем кнопку RegPatients с открытием нового окна
        self.RegPatients.clicked.connect(self.open_reg_mer3_window)

        # Связываем кнопку RedPatients с открытием нового окна
        self.RedPatients.clicked.connect(self.open_red_mer3_window)

        # Связываем кнопку DelPatients с методом удаления пациента
        self.DelPatients.clicked.connect(self.delete_patient)

        # Настройка таблицы DoctorSchedulesBd
        self.DoctorSchedulesBd.setSelectionBehavior(QAbstractItemView.SelectRows)  # Выделение всей строки
        self.DoctorSchedulesBd.setSelectionMode(QAbstractItemView.SingleSelection)  # Выбор только одной строки

    def open_reg_mer5_window(self):
        # Создаем и показываем новое окно
        self.reg_mer5_window = RegMerWindow5(self)
        self.reg_mer5_window.show()

    def open_red_mer5_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.AreasBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите участок для редактирования.")
            return

        # Получаем ID участка из выбранной строки
        area_id = self.areas_model.record(selected_row).value("area_id")

        # Создаем и показываем окно редактирования
        self.red_mer5_window = RedMerWindow5(area_id, self)
        self.red_mer5_window.show()

    def delete_area(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.AreasBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите участок для удаления.")
            return

        # Получаем ID участка из выбранной строки
        area_id = self.areas_model.record(selected_row).value("area_id")

        # Подтверждение удаления
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить этот участок?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirm == QMessageBox.No:
            return

        # Удаляем участок из базы данных
        query = QSqlQuery()
        query.prepare("DELETE FROM Areas WHERE area_id = :area_id")
        query.bindValue(":area_id", area_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Участок успешно удален!")
            self.areas_model.select()  # Обновляем модель таблицы AreasBd
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось удалить участок: {query.lastError().text()}")

    def open_red_mer3_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.PatientsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите пациента для редактирования.")
            return

        # Получаем ID пациента из выбранной строки
        patient_id = self.patients_model.record(selected_row).value("patient_id")

        # Создаем и показываем окно редактирования
        self.red_mer3_window = RedMerWindow3(patient_id, self)
        self.red_mer3_window.show()

    def open_reg_mer3_window(self):
        # Создаем и показываем новое окно
        self.reg_mer3_window = RegMerWindow3(self)
        self.reg_mer3_window.show()

    def delete_patient(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.PatientsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите пациента для удаления.")
            return

        # Получаем ID пациента из выбранной строки
        patient_id = self.patients_model.record(selected_row).value("patient_id")

        # Подтверждение удаления
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить этого пациента?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirm == QMessageBox.No:
            return

        # Удаляем пациента из базы данных
        query = QSqlQuery()
        query.prepare("DELETE FROM Patients WHERE patient_id = :patient_id")
        query.bindValue(":patient_id", patient_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Пациент успешно удален!")
            self.patients_model.select()  # Обновляем модель таблицы PatientsBd
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось удалить пациента: {query.lastError().text()}")

    def open_red_mer2_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.DoctorSchedulesBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите расписание для редактирования.")
            return

        # Получаем ID расписания из выбранной строки
        schedule_id = self.schedules_model.record(selected_row).value("schedule_id")

        # Создаем и показываем окно редактирования
        self.red_mer2_window = RedMerWindow2(schedule_id, self)
        self.red_mer2_window.show()

    def open_reg_mer2_window(self):
        # Создаем и показываем новое окно
        self.reg_mer2_window = RegMerWindow2(self)
        self.reg_mer2_window.show()

    def delete_schedule(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.DoctorSchedulesBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите расписание для удаления.")
            return

        # Получаем ID расписания из выбранной строки
        schedule_id = self.schedules_model.record(selected_row).value("schedule_id")

        # Подтверждение удаления
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить это расписание?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirm == QMessageBox.No:
            return

        # Удаляем расписание из базы данных
        query = QSqlQuery()
        query.prepare("DELETE FROM DoctorSchedules WHERE schedule_id = :schedule_id")
        query.bindValue(":schedule_id", schedule_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Расписание успешно удалено!")
            self.schedules_model.select()  # Обновляем модель таблицы DoctorSchedulesBd
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось удалить расписание: {query.lastError().text()}")

    def open_red_mer_window(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.DoctorsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите врача для редактирования.")
            return

        # Получаем ID врача из выбранной строки
        doctor_id = self.model.record(selected_row).value("doctor_id")

        # Создаем и показываем окно редактирования
        self.red_mer_window = RedMerWindow(doctor_id, self)
        self.red_mer_window.show()

    def delete_doctor(self):
        # Получаем индекс выбранной строки в таблице
        selected_row = self.DoctorsBd.currentIndex().row()
        if selected_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите врача для удаления.")
            return

        # Получаем ID врача из выбранной строки
        doctor_id = self.model.record(selected_row).value("doctor_id")

        # Подтверждение удаления
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить этого врача?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if confirm == QMessageBox.No:
            return

        # Удаляем врача из базы данных
        query = QSqlQuery()
        query.prepare("DELETE FROM Doctors WHERE doctor_id = :doctor_id")
        query.bindValue(":doctor_id", doctor_id)

        if query.exec():
            QMessageBox.information(self, "Успех", "Врач успешно удален!")
            self.model.select()  # Обновляем модель таблицы DoctorsBd
        else:
            QMessageBox.critical(self, "Ошибка", f"Не удалось удалить врача: {query.lastError().text()}")

    def open_reg_mer_window(self):
        # Создаем и показываем новое окно
        self.reg_mer_window = RegMerWindow(self)
        self.reg_mer_window.show()

    def setup_database(self):
        # Создаем соединение с базой данных SQLite
        db = QSqlDatabase.addDatabase("QSQLITE")
        db.setDatabaseName("hospital.db")

        if not db.open():
            QMessageBox.critical(self, "Ошибка", "Не удалось подключиться к базе данных.")
            return False

        # Создаем таблицу "Врачи", если она не существует
        query = QSqlQuery()
        query.exec("""
            CREATE TABLE IF NOT EXISTS Doctors (
                doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_name TEXT NOT NULL,
                first_name TEXT NOT NULL,
                middle_name TEXT,
                category TEXT,
                experience TEXT,
                date_of_birth DATE NOT NULL
            )
        """)

        if not query.isActive():
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать таблицу: {query.lastError().text()}")
            return False

        # Создаем таблицу "Участки", если она не существует
        query.exec("""
            CREATE TABLE IF NOT EXISTS Areas (
                area_id INTEGER PRIMARY KEY AUTOINCREMENT,
                area_name TEXT NOT NULL,
                nurse_count INTEGER NOT NULL DEFAULT 0  -- Новый столбец
            )
        """)

        if not query.isActive():
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать таблицу: {query.lastError().text()}")
            return False

        # Создаем таблицу "Расписание врачей", если она не существует
        query.exec("""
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
        """)

        if not query.isActive():
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать таблицу: {query.lastError().text()}")
            return False

        # Создаем таблицу "Пациенты", если она не существует
        query.exec("""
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
        """)

        if not query.isActive():
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать таблицу: {query.lastError().text()}")
            return False

        # Создаем таблицу "Посещения", если она не существует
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
            QMessageBox.critical(self, "Ошибка", f"Не удалось создать таблицу: {query.lastError().text()}")
            return False

        return True

def set_dark_theme(app):
    # Настройка палитры для темной темы
    dark_palette = QPalette()

    # Основные цвета
    dark_palette.setColor(QPalette.Window, QColor(53, 53, 53))  # Цвет фона окон
    dark_palette.setColor(QPalette.WindowText, Qt.white)  # Цвет текста окон
    dark_palette.setColor(QPalette.Base, QColor(35, 35, 35))  # Цвет фона для текстовых полей
    dark_palette.setColor(QPalette.AlternateBase, QColor(53, 53, 53))  # Альтернативный цвет фона
    dark_palette.setColor(QPalette.ToolTipBase, Qt.white)  # Цвет фона подсказок
    dark_palette.setColor(QPalette.ToolTipText, Qt.white)  # Цвет текста подсказок
    dark_palette.setColor(QPalette.Text, Qt.white)  # Цвет текста
    dark_palette.setColor(QPalette.Button, QColor(53, 53, 53))  # Цвет кнопок
    dark_palette.setColor(QPalette.ButtonText, Qt.white)  # Цвет текста кнопок
    dark_palette.setColor(QPalette.BrightText, Qt.red)  # Яркий текст (например, для ошибок)
    dark_palette.setColor(QPalette.Highlight, QColor(42, 130, 218))  # Цвет выделения
    dark_palette.setColor(QPalette.HighlightedText, Qt.black)  # Цвет текста выделения

    # Применяем палитру ко всем окнам
    app.setPalette(dark_palette)

    # Дополнительные стили для QSS
    app.setStyleSheet("""
        QToolTip {
            color: #ffffff;
            background-color: #2a82da;
            border: 1px solid white;
        }
        QMenuBar::item {
            background: transparent;
        }
        QMenuBar::item:selected {
            background: #555;
        }
        QMenu {
            background-color: #353535;
            color: white;
        }
        QMenu::item:selected {
            background-color: #2a82da;
        }
        QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QComboBox {
            background-color: #232323;
            color: white;
            border: 1px solid #555;
            padding: 3px;
        }
        QPushButton {
            background-color: #353535;
            color: white;
            border: 1px solid #555;
            padding: 5px;
        }
        QPushButton:hover {
            background-color: #454545;
        }
        QPushButton:pressed {
            background-color: #2a82da;
        }
        QMessageBox {
            background-color: #353535;
            color: white;
        }
        QMessageBox QLabel {
            color: white;
        }
        QMessageBox QPushButton {
            background-color: #454545;
            color: white;
            border: 1px solid #555;
            padding: 5px;
        }
        QMessageBox QPushButton:hover {
            background-color: #555;
        }
    """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Устанавливаем темную тему
    set_dark_theme(app)
    # Создаем и показываем главное окно
    window = MainWindow()
    window.show()

    sys.exit(app.exec())
