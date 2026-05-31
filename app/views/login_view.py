from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QMessageBox, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal

class LoginView(QWidget):
    # Signal emitted when login is successful, passing the user object
    login_successful = pyqtSignal(object)

    def __init__(self, auth_controller):
        super().__init__()
        self.auth_controller = auth_controller
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Login - Dental Clinic Management System")
        self.setFixedSize(400, 500)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Container frame for styling
        frame = QFrame()
        frame.setObjectName("LoginFrame")
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(40, 40, 40, 40)
        frame_layout.setSpacing(20)

        # Title
        title = QLabel("Dental Clinic\nManagement System")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setObjectName("HeaderLabel")
        frame_layout.addWidget(title)

        # Username
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        frame_layout.addWidget(self.username_input)

        # Password
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        frame_layout.addWidget(self.password_input)

        # Login Button
        self.login_btn = QPushButton("Login")
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_btn.clicked.connect(self.handle_login)
        frame_layout.addWidget(self.login_btn)

        layout.addWidget(frame)
        self.setLayout(layout)

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Error", "Please enter username and password.")
            return

        success, msg, user = self.auth_controller.login(username, password)
        if success:
            self.login_successful.emit(user)
        else:
            QMessageBox.critical(self, "Login Failed", msg)
