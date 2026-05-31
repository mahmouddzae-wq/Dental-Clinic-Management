from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base

class TreatmentType(enum.Enum):
    CLEANING = "Cleaning"
    FILLING = "Filling"
    EXTRACTION = "Extraction"
    WHITENING = "Whitening"
    ROOT_CANAL = "Root Canal"
    ORTHODONTICS = "Orthodontics"
    OTHER = "Other"

class Treatment(Base):
    __tablename__ = "treatments"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    dentist_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    treatment_type = Column(Enum(TreatmentType), nullable=False)
    description = Column(Text, nullable=True)
    cost = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Store path or serialized data for X-Ray images
    xray_image_path = Column(String(255), nullable=True)

    # Relationships
    patient = relationship("Patient", back_populates="treatments")
    dentist = relationship("User")
