from app.database import get_session
from app.models.user import User

class AuthController:
    def __init__(self):
        self.current_user = None

    def login(self, username, password):
        """Attempts to log in the user. Returns (success, message, user_object)."""
        session = get_session()
        try:
            user = session.query(User).filter(User.username == username).first()
            if not user:
                return False, "Invalid username or password", None
            
            if user.check_password(password):
                self.current_user = user
                return True, "Login successful", user
            else:
                return False, "Invalid username or password", None
        except Exception as e:
            return False, f"Database error: {str(e)}", None
        finally:
            session.close()

    def logout(self):
        self.current_user = None
