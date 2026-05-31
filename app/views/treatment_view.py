from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QDialog, 
    QFormLayout, QComboBox, QTextEdit, QLineEdit, QFileDialog
)
from app.models.treatment import TreatmentType

class TreatmentDialog(QDialog):
    def __init__(self, controller, current_user, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.current_user = current_user
        self.xray_path = ""
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Record Treatment")
        self.setFixedSize(400, 450)
        
        layout = QFormLayout(self)
        
        self.patient_combo = QComboBox()
        for p in self.controller.get_patients():
            self.patient_combo.addItem(p.full_name, p.id)
            
        self.type_combo = QComboBox()
        for t in TreatmentType:
            self.type_combo.addItem(t.value, t)
            
        self.cost_input = QLineEdit()
        self.cost_input.setPlaceholderText("0.00")
        
        self.desc_input = QTextEdit()
        
        # X-Ray upload
        xray_layout = QHBoxLayout()
        self.xray_label = QLabel("No file selected")
        xray_btn = QPushButton("Upload X-Ray")
        xray_btn.clicked.connect(self.upload_xray)
        xray_layout.addWidget(self.xray_label)
        xray_layout.addWidget(xray_btn)
        
        layout.addRow("Patient:", self.patient_combo)
        layout.addRow("Treatment Type:", self.type_combo)
        layout.addRow("Cost ($):", self.cost_input)
        layout.addRow("Description:", self.desc_input)
        layout.addRow("X-Ray Image:", xray_layout)
        
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addRow(btn_layout)
        
    def upload_xray(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select X-Ray Image", "", "Images (*.png *.jpg *.jpeg)")
        if file_path:
            self.xray_path = file_path
            self.xray_label.setText(file_path.split("/")[-1])
            
    def get_data(self):
        try:
            cost = float(self.cost_input.text()) if self.cost_input.text() else 0.0
        except ValueError:
            cost = 0.0
            
        return {
            "patient_id": self.patient_combo.currentData(),
            "dentist_id": self.current_user.id,
            "treatment_type": self.type_combo.currentData(),
            "description": self.desc_input.toPlainText().strip(),
            "cost": cost,
            "xray_image_path": self.xray_path
        }

class TreatmentView(QWidget):
    def __init__(self, controller, current_user):
        super().__init__()
        self.controller = controller
        self.current_user = current_user
        self.init_ui()
        self.load_treatments()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        header_layout = QHBoxLayout()
        title = QLabel("Dental Treatments")
        title.setObjectName("HeaderLabel")
        header_layout.addWidget(title)
        
        self.add_btn = QPushButton("Record Treatment")
        self.add_btn.clicked.connect(self.record_treatment)
        header_layout.addWidget(self.add_btn)
        
        layout.addLayout(header_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Patient ID", "Type", "Cost", "Date"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        layout.addWidget(self.table)
        
    def load_treatments(self):
        treatments = self.controller.get_all_treatments()
        self.table.setRowCount(len(treatments))
        for row, t in enumerate(treatments):
            self.table.setItem(row, 0, QTableWidgetItem(str(t.id)))
            self.table.setItem(row, 1, QTableWidgetItem(str(t.patient_id)))
            self.table.setItem(row, 2, QTableWidgetItem(t.treatment_type.value))
            self.table.setItem(row, 3, QTableWidgetItem(f"${t.cost:.2f}"))
            self.table.setItem(row, 4, QTableWidgetItem(t.created_at.strftime("%Y-%m-%d")))

    def record_treatment(self):
        dialog = TreatmentDialog(self.controller, self.current_user, self)
        if dialog.exec():
            data = dialog.get_data()
            success, msg = self.controller.add_treatment(data)
            if success:
                self.load_treatments()
            else:
                QMessageBox.critical(self, "Error", msg)
