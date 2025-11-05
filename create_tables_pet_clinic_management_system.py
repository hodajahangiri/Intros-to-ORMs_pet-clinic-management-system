# Required imports
from sqlalchemy import create_engine, Integer, String, Text, ForeignKey, DateTime, CheckConstraint
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column
from datetime import datetime


engine = create_engine('sqlite:///clinic.db')
Base = declarative_base()


class Owners(Base):
    __tablename__ = 'owners'

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(150), nullable=False)
    phone : Mapped[str] = mapped_column(String(15), nullable=False)
    email : Mapped[str] = mapped_column(String(350), unique=True)
    pets : Mapped[list['Pets']] = relationship("Pets", back_populates="owner")

class Pets(Base):
    __tablename__ = 'pets'

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(150),nullable=False)
    species : Mapped[str] = mapped_column(String(10),CheckConstraint("species IN ('Dog', 'Cat' , 'Bird')"), nullable=False)
    breed : Mapped[str] = mapped_column(String(200))
    age : Mapped[int] = mapped_column(Integer, CheckConstraint("age > 0"))
    owner_id : Mapped[int] = mapped_column(Integer, ForeignKey("owners.id"))
    owner : Mapped["Owners"] = relationship("Owners",back_populates="pets")
    pet_appointments : Mapped[list["Appointments"]] = relationship("Appointments", back_populates="pet_appointment")

class Appointments(Base):
    __tablename__ = "appointments"

    id : Mapped[int] = mapped_column(primary_key=True)
    pet_id : Mapped[int] = mapped_column(Integer, ForeignKey("pets.id"))
    veterinarian_id : Mapped[int] = mapped_column(Integer, ForeignKey("veterinarians.id"))
    appointment_date : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), nullable=False)
    notes : Mapped[str] = mapped_column(Text)
    status : Mapped[str] = mapped_column(String(10),CheckConstraint("status IN ('Scheduled', 'Completed' , 'Cancelled')"), default= "Scheduled")
    pet_appointment : Mapped["Pets"] = relationship("Pets", back_populates="pet_appointments")
    veterinarian_appointment : Mapped["Veterinarians"] = relationship("Veterinarians", back_populates="vet_appointments")

class Veterinarians(Base):
    __tablename__ = "veterinarians"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String(150),nullable=False)
    specialization : Mapped[str] = mapped_column(String(12), CheckConstraint("specialization IN ('General', 'Surgery', 'Dermatology')"))
    email : Mapped[str] = mapped_column(String(350), unique=True)
    vet_appointments : Mapped[list["Appointments"]] = relationship("Appointments",back_populates="veterinarian_appointment")


Base.metadata.create_all(bind=engine) #Add to the bottom of page











