from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from create_tables_pet_clinic_management_system import Pets



engine = create_engine('sqlite:///clinic.db')
Session = sessionmaker(bind=engine)
session = Session() #Create Sessions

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
