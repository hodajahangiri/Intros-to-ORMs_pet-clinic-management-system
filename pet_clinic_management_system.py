# Required imports
from sqlalchemy import create_engine, Integer, String, Text, ForeignKey, DateTime, CheckConstraint
from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column, sessionmaker
from datetime import datetime


engine = create_engine('sqlite:///clinic.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session() #Create Sessions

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


# import 6 owners to db
owner_eva_wilson = Owners(name="Eva Wilson", phone="+1 5056465297", email="eva.wilson@example.com")
owner_freddie_brown = Owners(name="Freddie Brown", phone="+1 3363815929", email="f.brown@example.com")
owner_randall_yates = Owners(name="Randall Yates", phone="+1 3059628471", email="randall.yates@example.com")
owner_jay_godfrey = Owners(name="Jay Godfrey", phone="+1 3057800450", email="j.godfrey@example.com")
owner_teresa_sanford = Owners(name="Teresa Sanford", phone="+1 3054128918", email="teres.s@example.com")
owner_sandy_preston = Owners(name="Sandy Preston", phone="+1 7089098964", email="sandy.preston@example.com")


# import 12 pets to db
pet_marley = Pets(name="Marley", species="Dog", breed="English cocker spaniel", age=1, owner=owner_eva_wilson)
pet_ivory = Pets(name="Ivory", species="Dog", breed="Bearded collie", age=5, owner=owner_eva_wilson)
pet_godiva = Pets(name="Godiva", species="Dog", breed="Field spaniel", age=10, owner=owner_freddie_brown)
pet_buck = Pets(name="Buck", species="Cat", breed="Saint Helen", age=2, owner=owner_randall_yates)
pet_stella = Pets(name="Stella", species="Cat", breed="Balinese", age=7, owner=owner_randall_yates)
pet_scrappy = Pets(name="Scrappy", species="Cat", breed="Sterling", age=1, owner=owner_eva_wilson)
pet_ellie = Pets(name="Ellie", species="Bird", breed="Parakeet", age=4, owner=owner_jay_godfrey)
pet_basil = Pets(name="Basil", species="Bird", breed="Cockatiel", age=8, owner=owner_teresa_sanford)
pet_lassie = Pets(name="Lassie", species="Bird", breed="Finch", age=3, owner=owner_sandy_preston)
pet_riggs = Pets(name="Riggs", species="Dog", breed="Australian shepherd", age=6, owner=owner_sandy_preston)
pet_peter = Pets(name="Peter", species="Dog", breed="Dalmatian", age=7, owner=owner_teresa_sanford)
pet_Cassis = Pets(name="Cassis", species="Cat", breed="Persian", age=3, owner=owner_freddie_brown)


# import 3 veterinarians to db
vet_francis_bowman = Veterinarians(name="Francis Bowman", specialization="General", email="francis.b@example.com")
vet_mohammad_ash = Veterinarians(name="Mohammad Ash", specialization="General", email="m.ash@example.com")
vet_bertha_holt = Veterinarians(name="Bertha Holt", specialization="Surgery", email="bertha_holt@example.com")
vet_kerry_bass = Veterinarians(name="Kerry Bass", specialization="Dermatology", email="kerry.bass@example.com")


# import 17 appointments to db
date_format = "%Y-%m-%d %H:%M:%S"

appointment_1 = Appointments(pet_appointment=pet_marley, veterinarian_appointment=vet_francis_bowman, appointment_date = datetime.strptime('2025-01-24 11:30:00',date_format), notes="Next visit:1 month later", status="Scheduled")
appointment_2 = Appointments(pet_appointment=pet_marley, veterinarian_appointment=vet_bertha_holt, appointment_date = datetime.strptime('2025-03-03 12:30:00',date_format), notes="Next visit:1 year later", status="Completed")
appointment_3 = Appointments(pet_appointment=pet_marley, veterinarian_appointment=vet_kerry_bass, appointment_date = datetime.strptime('2025-03-12 13:30:00',date_format), notes="Pet feels good, no need appointment.", status="Cancelled")
appointment_4 = Appointments(pet_appointment=pet_ivory, veterinarian_appointment=vet_mohammad_ash, appointment_date = datetime.strptime('2025-03-27 14:30:00',date_format), notes="Everything id fine.", status="Scheduled")
appointment_5 = Appointments(pet_appointment=pet_godiva, veterinarian_appointment=vet_kerry_bass, appointment_date = datetime.strptime('2025-03-31 15:30:00',date_format), notes="Next visit:3 months later", status="Completed")
appointment_6 = Appointments(pet_appointment=pet_buck, veterinarian_appointment=vet_kerry_bass, appointment_date = datetime.strptime('2025-04-01 11:30:00',date_format), notes="Next visit:1 month later", status="Completed")
appointment_7 = Appointments(pet_appointment=pet_stella, veterinarian_appointment=vet_mohammad_ash, appointment_date = datetime.strptime('2025-05-08 10:30:00',date_format), notes="Next visit:6 months later", status="Scheduled")
appointment_8 = Appointments(pet_appointment=pet_stella, veterinarian_appointment=vet_bertha_holt, appointment_date = datetime.strptime('2025-05-15 11:30:00',date_format), notes="Next visit:2 months later", status="Completed")
appointment_9 = Appointments(pet_appointment=pet_scrappy, veterinarian_appointment=vet_bertha_holt, appointment_date = datetime.strptime('2025-05-20 12:30:00',date_format), notes="Owner cancelled.", status="Cancelled")
appointment_10 = Appointments(pet_appointment=pet_lassie, veterinarian_appointment=vet_kerry_bass, appointment_date = datetime.strptime('2025-05-26 13:30:00',date_format), notes="Next visit:1 month later", status="Completed")
appointment_11 = Appointments(pet_appointment=pet_riggs, veterinarian_appointment=vet_francis_bowman, appointment_date = datetime.strptime('2025-06-05 14:30:00',date_format), notes="Next visit:2 months later", status="Scheduled")
appointment_12 = Appointments(pet_appointment=pet_peter, veterinarian_appointment=vet_kerry_bass, appointment_date = datetime.strptime('2025-06-18 15:30:00',date_format), notes="Vet has an emergency meeting.", status="Cancelled")
appointment_13 = Appointments(pet_appointment=pet_Cassis, veterinarian_appointment=vet_francis_bowman, appointment_date = datetime.strptime('2025-07-10 09:30:00',date_format), notes="Next visit:1 year later", status="Completed")
appointment_14 = Appointments(pet_appointment=pet_Cassis, veterinarian_appointment=vet_mohammad_ash, appointment_date = datetime.strptime('2025-07-25 10:30:00',date_format), notes="Next visit:6 months later", status="Scheduled")
appointment_15 = Appointments(pet_appointment=pet_basil, veterinarian_appointment=vet_mohammad_ash, appointment_date = datetime.strptime('2025-09-01 11:30:00',date_format), notes="Next visit:1 year later", status="Completed")
appointment_16 = Appointments(pet_appointment=pet_ellie, veterinarian_appointment=vet_francis_bowman, appointment_date = datetime.strptime('2025-01-24 13:30:00',date_format), notes="Next visit:1 month later", status="Scheduled")
appointment_17 = Appointments(pet_appointment=pet_ellie, veterinarian_appointment=vet_bertha_holt, appointment_date = datetime.strptime('2025-03-03 14:30:00',date_format), notes="Next visit:1 year later", status="Completed")



# Add all data in session
session.add_all([owner_eva_wilson, owner_freddie_brown, owner_randall_yates, owner_jay_godfrey, owner_teresa_sanford, owner_sandy_preston])
# Add data to DB
session.commit()




# SELECT data From database
pet = session.get(Pets, 1) # SELECT * FROM pets WHERE id = 1
print(f"All appointments for owner: {pet.owner.name} - pet_name: {pet.name} ")
counter = 1
for appointment in pet.pet_appointments:
    print(f"------------------- appointment : {counter} -------------")
    print(f"vet_name: {appointment.veterinarian_appointment.name}")
    print(f"vet_email: {appointment.veterinarian_appointment.email}")
    print(f"appointment_date: {appointment.appointment_date}")
    print(f"appointment_status: {appointment.status}")
    counter += 1











