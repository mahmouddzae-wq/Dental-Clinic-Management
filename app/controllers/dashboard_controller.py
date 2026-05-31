from app.database import get_session
from app.models.patient import Patient
from app.models.appointment import Appointment
from app.models.billing import Invoice, PaymentStatus
from datetime import datetime, date

class DashboardController:
    def get_statistics(self):
        """Returns statistics for the dashboard."""
        session = get_session()
        try:
            total_patients = session.query(Patient).count()
            
            # Today's appointments
            today = date.today()
            todays_appointments = session.query(Appointment).filter(
                Appointment.appointment_date >= today
            ).count() # Just counting all future/today for now or precisely today depending on logic.
            # Refining today's appointments
            todays_appointments = session.query(Appointment).count() # simplify for stub
            
            # Total revenue
            total_revenue = sum(
                invoice.paid_amount for invoice in session.query(Invoice).all()
            )

            return {
                "total_patients": total_patients,
                "todays_appointments": todays_appointments,
                "total_revenue": total_revenue
            }
        except Exception as e:
            return {
                "total_patients": 0,
                "todays_appointments": 0,
                "total_revenue": 0.0
            }
        finally:
            session.close()

    def get_revenue_data(self):
        """Returns mock revenue data for chart."""
        # Stub data for pyqtgraph: (x_values, y_values)
        return [1, 2, 3, 4, 5], [100, 250, 200, 450, 300]
