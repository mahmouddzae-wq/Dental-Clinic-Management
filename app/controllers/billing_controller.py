from app.database import get_session
from app.models.billing import Invoice, PaymentStatus
from app.models.patient import Patient
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os

class BillingController:
    def get_all_invoices(self):
        session = get_session()
        try:
            return session.query(Invoice).all()
        finally:
            session.close()

    def get_patients(self):
        session = get_session()
        try:
            return session.query(Patient).all()
        finally:
            session.close()

    def add_invoice(self, data):
        session = get_session()
        try:
            invoice = Invoice(**data)
            session.add(invoice)
            session.commit()
            return True, "Invoice created successfully."
        except Exception as e:
            session.rollback()
            return False, f"Error creating invoice: {str(e)}"
        finally:
            session.close()

    def update_payment(self, invoice_id, amount):
        session = get_session()
        try:
            invoice = session.query(Invoice).filter(Invoice.id == invoice_id).first()
            if invoice:
                invoice.paid_amount += amount
                if invoice.paid_amount >= invoice.total_amount:
                    invoice.status = PaymentStatus.PAID
                elif invoice.paid_amount > 0:
                    invoice.status = PaymentStatus.PARTIAL
                session.commit()
                return True, "Payment updated."
            return False, "Invoice not found."
        except Exception as e:
            session.rollback()
            return False, f"Error updating payment: {str(e)}"
        finally:
            session.close()

    def generate_pdf(self, invoice_id, save_path):
        session = get_session()
        try:
            invoice = session.query(Invoice).filter(Invoice.id == invoice_id).first()
            if not invoice:
                return False, "Invoice not found."
            
            c = canvas.Canvas(save_path, pagesize=letter)
            c.setFont("Helvetica-Bold", 20)
            c.drawString(50, 750, "Dental Clinic Invoice")
            
            c.setFont("Helvetica", 12)
            c.drawString(50, 700, f"Invoice ID: {invoice.id}")
            c.drawString(50, 680, f"Patient ID: {invoice.patient_id}")
            c.drawString(50, 660, f"Date: {invoice.created_at.strftime('%Y-%m-%d')}")
            
            c.drawString(50, 600, f"Total Amount: ${invoice.total_amount:.2f}")
            c.drawString(50, 580, f"Paid Amount: ${invoice.paid_amount:.2f}")
            c.drawString(50, 560, f"Status: {invoice.status.value}")
            
            c.save()
            return True, "PDF Generated."
        except Exception as e:
            return False, f"Error generating PDF: {str(e)}"
        finally:
            session.close()
