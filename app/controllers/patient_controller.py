from app.database import get_session
from app.models.patient import Patient

class PatientController:
    def get_all_patients(self):
        session = get_session()
        try:
            return session.query(Patient).all()
        finally:
            session.close()
            
    def search_patients(self, query):
        session = get_session()
        try:
            return session.query(Patient).filter(Patient.full_name.ilike(f"%{query}%")).all()
        finally:
            session.close()

    def add_patient(self, data):
        session = get_session()
        try:
            patient = Patient(**data)
            session.add(patient)
            session.commit()
            return True, "Patient added successfully."
        except Exception as e:
            session.rollback()
            return False, f"Error adding patient: {str(e)}"
        finally:
            session.close()

    def update_patient(self, patient_id, data):
        session = get_session()
        try:
            patient = session.query(Patient).filter(Patient.id == patient_id).first()
            if patient:
                for key, value in data.items():
                    setattr(patient, key, value)
                session.commit()
                return True, "Patient updated successfully."
            return False, "Patient not found."
        except Exception as e:
            session.rollback()
            return False, f"Error updating patient: {str(e)}"
        finally:
            session.close()
            
    def delete_patient(self, patient_id):
        session = get_session()
        try:
            patient = session.query(Patient).filter(Patient.id == patient_id).first()
            if patient:
                session.delete(patient)
                session.commit()
                return True, "Patient deleted successfully."
            return False, "Patient not found."
        except Exception as e:
            session.rollback()
            return False, f"Error deleting patient: {str(e)}"
        finally:
            session.close()
