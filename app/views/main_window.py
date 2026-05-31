from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLabel, QStackedWidget, QFrame
)
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self, user, logout_callback):
        super().__init__()
        self.user = user
        self.logout_callback = logout_callback
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle(f"Dental Clinic Management System - Logged in as {self.user.full_name}")
        self.setMinimumSize(1024, 768)

        # Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(250)
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 20)
        sidebar_layout.setSpacing(10)

        # App Title in Sidebar
        title_label = QLabel(" Dental Clinic")
        title_label.setObjectName("HeaderLabel")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(title_label)
        sidebar_layout.addSpacing(30)

        # Navigation Buttons
        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_dashboard.setCheckable(True)
        self.btn_dashboard.setChecked(True)
        
        self.btn_patients = QPushButton("Patients")
        self.btn_patients.setCheckable(True)
        
        self.btn_appointments = QPushButton("Appointments")
        self.btn_appointments.setCheckable(True)

        self.btn_treatments = QPushButton("Treatments")
        self.btn_treatments.setCheckable(True)

        self.btn_billing = QPushButton("Billing")
        self.btn_billing.setCheckable(True)
        
        # Add buttons to sidebar
        nav_buttons = [
            self.btn_dashboard, self.btn_patients, self.btn_appointments, 
            self.btn_treatments, self.btn_billing
        ]
        
        for btn in nav_buttons:
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()

        # Logout Button
        self.btn_logout = QPushButton("Logout")
        self.btn_logout.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_logout.clicked.connect(self.logout_callback)
        sidebar_layout.addWidget(self.btn_logout)

        main_layout.addWidget(self.sidebar)

        # Main Content Area (Stacked Widget)
        self.stacked_widget = QStackedWidget()
        
        # Instantiate Controllers
        from app.controllers.dashboard_controller import DashboardController
        from app.controllers.patient_controller import PatientController
        from app.controllers.appointment_controller import AppointmentController
        from app.controllers.treatment_controller import TreatmentController
        from app.controllers.billing_controller import BillingController
        
        self.dashboard_controller = DashboardController()
        self.patient_controller = PatientController()
        self.appointment_controller = AppointmentController()
        self.treatment_controller = TreatmentController()
        self.billing_controller = BillingController()

        # Instantiate Views
        from app.views.dashboard_view import DashboardView
        from app.views.patient_view import PatientView
        from app.views.appointment_view import AppointmentView
        from app.views.treatment_view import TreatmentView
        from app.views.billing_view import BillingView
        
        self.page_dashboard = DashboardView(self.dashboard_controller)
        self.page_patients = PatientView(self.patient_controller)
        self.page_appointments = AppointmentView(self.appointment_controller)
        self.page_treatments = TreatmentView(self.treatment_controller, self.user)
        self.page_billing = BillingView(self.billing_controller)

        self.stacked_widget.addWidget(self.page_dashboard)
        self.stacked_widget.addWidget(self.page_patients)
        self.stacked_widget.addWidget(self.page_appointments)
        self.stacked_widget.addWidget(self.page_treatments)
        self.stacked_widget.addWidget(self.page_billing)

        main_layout.addWidget(self.stacked_widget)

        # Navigation logic
        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0, self.btn_dashboard))
        self.btn_patients.clicked.connect(lambda: self.switch_page(1, self.btn_patients))
        self.btn_appointments.clicked.connect(lambda: self.switch_page(2, self.btn_appointments))
        self.btn_treatments.clicked.connect(lambda: self.switch_page(3, self.btn_treatments))
        self.btn_billing.clicked.connect(lambda: self.switch_page(4, self.btn_billing))

    def switch_page(self, index, active_button):
        self.stacked_widget.setCurrentIndex(index)
        
        # Uncheck all other buttons
        buttons = [self.btn_dashboard, self.btn_patients, self.btn_appointments, self.btn_treatments, self.btn_billing]
        for btn in buttons:
            if btn != active_button:
                btn.setChecked(False)
        
        active_button.setChecked(True)
