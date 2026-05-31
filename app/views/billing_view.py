from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QDialog, 
    QFormLayout, QComboBox, QLineEdit, QFileDialog
)
from app.models.billing import PaymentStatus

class InvoiceDialog(QDialog):
    def __init__(self, controller, parent=None):
        super().__init__(parent)
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Create Invoice")
        self.setFixedSize(300, 200)
        
        layout = QFormLayout(self)
        
        self.patient_combo = QComboBox()
        for p in self.controller.get_patients():
            self.patient_combo.addItem(p.full_name, p.id)
            
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("0.00")
        
        layout.addRow("Patient:", self.patient_combo)
        layout.addRow("Total Amount ($):", self.amount_input)
        
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Create")
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        layout.addRow(btn_layout)
        
    def get_data(self):
        try:
            total = float(self.amount_input.text()) if self.amount_input.text() else 0.0
        except ValueError:
            total = 0.0
            
        return {
            "patient_id": self.patient_combo.currentData(),
            "total_amount": total
        }

class BillingView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.init_ui()
        self.load_invoices()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        header_layout = QHBoxLayout()
        title = QLabel("Billing & Invoices")
        title.setObjectName("HeaderLabel")
        header_layout.addWidget(title)
        
        self.add_btn = QPushButton("Create Invoice")
        self.add_btn.clicked.connect(self.create_invoice)
        header_layout.addWidget(self.add_btn)
        
        layout.addLayout(header_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Patient ID", "Total Amount", "Paid", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        layout.addWidget(self.table)
        
        actions_layout = QHBoxLayout()
        self.export_btn = QPushButton("Export to PDF")
        self.export_btn.clicked.connect(self.export_pdf)
        actions_layout.addStretch()
        actions_layout.addWidget(self.export_btn)
        
        layout.addLayout(actions_layout)

    def load_invoices(self):
        invoices = self.controller.get_all_invoices()
        self.table.setRowCount(len(invoices))
        for row, inv in enumerate(invoices):
            self.table.setItem(row, 0, QTableWidgetItem(str(inv.id)))
            self.table.setItem(row, 1, QTableWidgetItem(str(inv.patient_id)))
            self.table.setItem(row, 2, QTableWidgetItem(f"${inv.total_amount:.2f}"))
            self.table.setItem(row, 3, QTableWidgetItem(f"${inv.paid_amount:.2f}"))
            self.table.setItem(row, 4, QTableWidgetItem(inv.status.value))

    def create_invoice(self):
        dialog = InvoiceDialog(self.controller, self)
        if dialog.exec():
            data = dialog.get_data()
            success, msg = self.controller.add_invoice(data)
            if success:
                self.load_invoices()
            else:
                QMessageBox.critical(self, "Error", msg)

    def export_pdf(self):
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an invoice first.")
            return
            
        invoice_id = int(self.table.item(current_row, 0).text())
        file_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", f"Invoice_{invoice_id}.pdf", "PDF Files (*.pdf)")
        
        if file_path:
            success, msg = self.controller.generate_pdf(invoice_id, file_path)
            if success:
                QMessageBox.information(self, "Success", "PDF exported successfully!")
            else:
                QMessageBox.critical(self, "Error", msg)
