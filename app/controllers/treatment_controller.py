from app.database import get_session
from app.models.treatment import Treatment, TreatmentType
from app.models.patient import Patient
from app.models.user import User

class TreatmentController:
    def get_all_treatments(self):
        session = get_session()
        try:
            return session.query(Treatment).all()
        finally:
            session.close()

    def get_patients(self):
        session = get_session()
        try:
            return session.query(Patient).all()
        finally:
            session.close()
            
    def get_dentists(self):
        session = get_session()
        try:
            # Assuming RoleEnum is handled, just fetching all users for now
            return session.query(User).all() 
        finally:
            session.close()

    def add_treatment(self, data):
        session = get_session()
        try:
            treatment = Treatment(**data)
            session.add(treatment)
            session.commit()
            return True, "Treatment recorded successfully."
        except Exception as e:
            session.rollback()
            return False, f"Error recording treatment: {str(e)}"
        finally:
            session.close()
