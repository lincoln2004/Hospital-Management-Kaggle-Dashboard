import pandas as pd
import numpy as np 
from uuid import uuid4
from faker import Faker
from datetime import date

class Staff_Generator:
    
    
    def generate_staffdata(self, rows):
        
        if rows < 1000 or rows is None or not isinstance(rows,int):
            rows = 1000 
        
        id = self.random_id(rows)    
        name = self.random_name(rows)
        role = self.random_role(rows)
        service = self.random_service(rows)
        
        
        final = pd.concat([id, name, role, service], axis=1)
        final = final.sample(frac=1).reset_index(drop=True)
        
        return final
    
    def generate_staff_schedule(self, staffs:pd.DataFrame, year=2025):
        
        if staffs is None or staffs.empty:
            return None
        
        size = date(year, 12,28).isocalendar().week
        
        doctors = staffs[ staffs['role'] == 'doctor'][['staff_name','service']]
        week_probs = np.random.dirichlet(np.ones(doctors['staff_name'].shape[0]), size=1)[0]
        
        weeks = np.random.choice(a=doctors['staff_name'].to_list(), size=size, p=week_probs)
        
        present_probs = np.random.dirichlet(np.ones(2), size=1)[0]
        present = np.random.choice(a=[0,1], size=size, p=present_probs)
        
        result = pd.DataFrame()
        result['week'] = range(1,(size+1))
        result['staff_name'] = weeks
        result['service'] = result['staff_name'].map( doctors.set_index('staff_name')['service'])
        result['present'] = present
        result['year'] = np.full(result.shape[0], year)
        
        return result
    
    def random_id(self, samples ):
        
        result = []
        
        for _ in range(0, samples):
            result.append(uuid4())
            
        return pd.DataFrame({'staff_id': result}).sample(frac=1).reset_index(drop=True)
    
    def random_name(self, samples ):
        
        faker = Faker('pt_BR')
        result = set()
        
        while len(result) < samples: 
            name = f'{faker.first_name()} {faker.last_name()} {faker.last_name()}'

            result.add(name)
           
        return  pd.DataFrame({'staff_name': list(result)}).sample(frac=1).reset_index(drop=True)
    
    def random_role(self, samples):
        
        choices = ['doctor', 'nurse', 'nursing_assistant']
        prob = [.1, .4, .5]
        
        result = np.random.choice(a=choices, size=samples, p=prob)
        
        return pd.DataFrame({'role': result}).sample(frac=1).reset_index(drop=True)
    
    def random_service(self, samples):
        
        choices = ['emergency', 'surgery', 'general_medicine', 'ICU']
        prob = np.random.dirichlet(np.ones(4), size=1)[0]
        
        result = np.random.choice(a=choices, size=samples, p=prob)
        
        return pd.DataFrame({'service': result}).sample(frac=1).reset_index(drop=True)
    
