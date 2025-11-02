from .patient_generator import PatientDataGenerator
from .weekly_service_generator import WeeklyService_Generator
from .staff_generators import Staff_Generator

class HospitalDataGenerator:
    
    def __init__(self):
        self.patients = PatientDataGenerator()
        self.weekly = WeeklyService_Generator()
        self.staff = Staff_Generator()
    
    def generate(self, patients_rows, weekly_rows, staff_rows, year=2025): 
        
        patients = self.patients.generate_patient_data(patients_rows, year)
        weekly = self.weekly.generate_weekly_data(patients, weekly_rows, year)
        staff = self.staff.generate_staffdata(staff_rows)
        schedule = self.staff.generate_staff_schedule(staff, year)
        
        patients.to_csv('data/patients.csv', index=False)
        weekly.to_csv('data/weekly.csv', index=False)
        staff.to_csv('data/staff.csv', index=False)
        schedule.to_csv('data/schedule.csv', index=False)