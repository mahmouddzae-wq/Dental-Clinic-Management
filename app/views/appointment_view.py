from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QDialog, 
    QFormLayout, QComboBox, QDateTimeEdit, QTextEdit
)
from PyQt6.QtCore import Qt, QDateTime
from app.models.appointment import AppointmentStatus

class AppointmentDialog(QDialog):
    def __init__(self, controller, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Schedule Appointment")
        self.setFixedSize(400, 300)
        
        layout = QFormLayout(self)
        
        self.patient_combo = QComboBox()
        self.patients = self.controller.get_patients()
        for p in self.patients:
            self.patient_combo.addItem(p.full_name, p.id)
            
        self.datetime_input = QDateTimeEdit(QDateTime.currentDateTime())
        self.datetime_input.setCalendarPopup(True)
        
        self.notes_input = QTextEdit()
        
        layout.addRow("Patient:", self.patient_combo)
        layout.addRow("Date & Time:", self.datetime_input)
        layout.addRow("Notes:", self.notes_input)
        
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Schedule")
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addRow(btn_layout)
        
    def get_data(self):
        patient_id = self.patient_combo.currentData()
        dt = self.datetime_input.dateTime().toPyDateTime()
        return {
            "patient_id": patient_id,
            "appointment_date": dt,
            "notes": self.notes_input.toPlainText().strip()
        }

class AppointmentView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.init_ui()
        self.load_appointments()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        header_layout = QHBoxLayout()
        title = QLabel("Appointments")
        title.setObjectName("HeaderLabel")
        header_layout.addWidget(title)
        
        self.add_btn = QPushButton("Schedule Appointment")
        self.add_btn.clicked.connect(self.schedule_appointment)
        header_layout.addWidget(self.add_btn)
        
        layout.addLayout(header_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Patient ID", "Date", "Status", "Notes"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        layout.addWidget(self.table)
        
    def load_appointments(self):
        appointments = self.controller.get_all_appointments()
        self.table.setRowCount(len(appointments))
        for row, a in enumerate(appointments):
            self.table.setItem(row, 0, QTableWidgetItem(str(a.id)))
            self.table.setItem(row, 1, QTableWidgetItem(str(a.patient_id)))
            self.table.setItem(row, 2, QTableWidgetItem(a.appointment_date.strftime("%Y-%m-%d %H:%M")))
            self.table.setItem(row, 3, QTableWidgetItem(a.status.value))
            self.table.setItem(row, 4, QTableWidgetItem(a.notes or ""))

    def schedule_appointment(self):
        dialog = AppointmentDialog(self.controller, self)
        if dialog.exec():
            data = dialog.get_data()
            if not data["patient_id"]:
                QMessageBox.warning(self, "Error", "Must select a patient.")
                return
            success, msg = self.controller.add_appointment(data)
            if success:
                self.load_appointments()
            else:
                QMessageBox.critical(self, "Error", msg)
