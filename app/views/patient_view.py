from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QDialog, QFormLayout
)
from PyQt6.QtCore import Qt

class PatientDialog(QDialog):
    def __init__(self, parent=None, patient=None):
        super().__init__(parent)
        self.patient = patient
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Patient Details")
        self.setFixedSize(400, 400)
        
        layout = QFormLayout(self)
        
        self.name_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.address_input = QLineEdit()
        
        layout.addRow("Full Name:", self.name_input)
        layout.addRow("Phone Number:", self.phone_input)
        layout.addRow("Address:", self.address_input)
        
        if self.patient:
            self.name_input.setText(self.patient.full_name)
            self.phone_input.setText(self.patient.phone_number or "")
            self.address_input.setText(self.patient.address or "")
            
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addRow(btn_layout)
        
    def get_data(self):
        return {
            "full_name": self.name_input.text().strip(),
            "phone_number": self.phone_input.text().strip(),
            "address": self.address_input.text().strip(),
        }

class PatientView(QWidget):
    def __init__(self, patient_controller):
        super().__init__()
        self.controller = patient_controller
        self.init_ui()
        self.load_patients()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Patients")
        title.setObjectName("HeaderLabel")
        header_layout.addWidget(title)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search patients...")
        self.search_input.setFixedWidth(250)
        self.search_input.textChanged.connect(self.handle_search)
        header_layout.addWidget(self.search_input)
        
        self.add_btn = QPushButton("Add New Patient")
        self.add_btn.clicked.connect(self.add_patient)
        header_layout.addWidget(self.add_btn)
        
        layout.addLayout(header_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Address"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.itemDoubleClicked.connect(self.edit_patient)
        
        layout.addWidget(self.table)
        
    def load_patients(self, patients=None):
        if patients is None:
            patients = self.controller.get_all_patients()
            
        self.table.setRowCount(len(patients))
        for row, p in enumerate(patients):
            self.table.setItem(row, 0, QTableWidgetItem(str(p.id)))
            self.table.setItem(row, 1, QTableWidgetItem(p.full_name))
            self.table.setItem(row, 2, QTableWidgetItem(p.phone_number or "N/A"))
            self.table.setItem(row, 3, QTableWidgetItem(p.address or "N/A"))
            
    def handle_search(self, text):
        if text:
            patients = self.controller.search_patients(text)
            self.load_patients(patients)
        else:
            self.load_patients()

    def add_patient(self):
        dialog = PatientDialog(self)
        if dialog.exec():
            data = dialog.get_data()
            if not data["full_name"]:
                QMessageBox.warning(self, "Error", "Name is required.")
                return
            success, msg = self.controller.add_patient(data)
            if success:
                self.load_patients()
            else:
                QMessageBox.critical(self, "Error", msg)

    def edit_patient(self, item):
        row = item.row()
        patient_id = int(self.table.item(row, 0).text())
        
        # Get patient instance from controller (inefficient but simple for now)
        patients = self.controller.get_all_patients()
        patient = next((p for p in patients if p.id == patient_id), None)
        
        if patient:
            dialog = PatientDialog(self, patient)
            if dialog.exec():
                data = dialog.get_data()
                if not data["full_name"]:
                    QMessageBox.warning(self, "Error", "Name is required.")
                    return
                success, msg = self.controller.update_patient(patient_id, data)
                if success:
                    self.load_patients()
                else:
                    QMessageBox.critical(self, "Error", msg)
