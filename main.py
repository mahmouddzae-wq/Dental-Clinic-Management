import sys
import os
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from app.database import init_db, get_session
from app.models.user import User, RoleEnum
from PyQt6.QtWidgets import QApplication
from app.controllers.auth_controller import AuthController
from app.views.login_view import LoginView
from app.views.main_window import MainWindow

def seed_db():
    init_db()
    session = get_session()
    
    # Check if admin exists
    admin = session.query(User).filter(User.username == "admin").first()
    if not admin:
        print("Creating default admin user...")
        admin_user = User(
            username="admin",
            role=RoleEnum.ADMIN,
            full_name="System Administrator"
        )
        admin_user.set_password("admin123")
        session.add(admin_user)
        session.commit()
        print("Admin user created (admin / admin123).")
    session.close()

class AppManager:
    def __init__(self, app):
        self.app = app
        self.auth_controller = AuthController()
        
        # Load Theme
        self.load_theme("light_theme.qss")

        self.login_view = LoginView(self.auth_controller)
        self.login_view.login_successful.connect(self.show_main_window)
        
        self.main_window = None

    def load_theme(self, theme_name):
        theme_path = Path(__file__).resolve().parent / "app" / "assets" / "styles" / theme_name
        if theme_path.exists():
            with open(theme_path, "r") as f:
                self.app.setStyleSheet(f.read())
        else:
            print(f"Warning: Theme {theme_path} not found.")

    def start(self):
        self.login_view.show()

    def show_main_window(self, user):
        self.login_view.hide()
        self.main_window = MainWindow(user, self.logout)
        self.main_window.show()

    def logout(self):
        self.auth_controller.logout()
        if self.main_window:
            self.main_window.close()
            self.main_window = None
        self.login_view.username_input.clear()
        self.login_view.password_input.clear()
        self.login_view.show()

if __name__ == "__main__":
    seed_db()
    app = QApplication(sys.argv)
    manager = AppManager(app)
    manager.start()
    sys.exit(app.exec())
