from app.database import get_session
from app.models.appointment import Appointment, AppointmentStatus
from app.models.patient import Patient

class AppointmentController:
    def get_all_appointments(self):
        session = get_session()
        try:
            return session.query(Appointment).all()
        finally:
            session.close()

    def get_patients(self):
        session = get_session()
        try:
            return session.query(Patient).all()
        finally:
            session.close()

    def add_appointment(self, data):
        session = get_session()
        try:
            appointment = Appointment(**data)
            session.add(appointment)
            session.commit()
            return True, "Appointment scheduled successfully."
        except Exception as e:
            session.rollback()
            return False, f"Error adding appointment: {str(e)}"
        finally:
            session.close()

    def update_status(self, appointment_id, status: AppointmentStatus):
        session = get_session()
        try:
            appointment = session.query(Appointment).filter(Appointment.id == appointment_id).first()
            if appointment:
                appointment.status = status
                session.commit()
                return True, "Status updated."
            return False, "Appointment not found."
        except Exception as e:
            session.rollback()
            return False, f"Error updating status: {str(e)}"
        finally:
            session.close()
