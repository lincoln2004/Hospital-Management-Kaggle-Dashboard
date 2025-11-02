import pandas as pd 
import numpy as np
from faker import Faker
from uuid import uuid4
from scipy.stats import truncnorm


class PatientDataGenerator:

    def generate_patient_data(self, rows, year=2025):
        
        if rows < 1000 or rows is None or not isinstance(rows,int):
            rows = 1000 
        
        id = self.random_id(rows)    
        name = self.random_name(rows)
        age = self.random_age(rows)
        dates = self.date_features(rows, year) 
        service = self.random_service(rows)
        satisfaction = self.random_satisfaction(rows)
        
        final = pd.concat([id, name, age, dates, service, satisfaction], axis=1)
        final = final.sample(frac=1).reset_index(drop=True)
        
        return final
        
    
    def random_name(self, samples=1):
        faker = Faker('pt_BR')
        result = []
        
        for _ in range(0,samples):
            result.append(f'{faker.first_name()} {faker.last_name()}')
        
        result = pd.DataFrame({'name': result})
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result 
    
    def random_id(self, samples=1):
        
        result = []
        for _ in range(0,samples):
            
            result.append(uuid4())
            
        result = pd.DataFrame({'patient_id': result})
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result 
    
    def __simple_random_age(self, samples, std=5):
        
        center = np.random.uniform(10, 90, 1)
        
        a, b = (10 - center)/ std, (100 - center)/std 
        
        final = truncnorm.rvs(a,b, loc=center, scale=std, size=samples)
        
        final = pd.DataFrame({'age': final})
        final = final.sample(frac=1).reset_index(drop=True)
        
        return final
    
    def random_age(self, samples, std=5):
        
        agegroup = np.random.randint(3, 8)    
        
        centers = np.linspace(10, 90, agegroup) + np.random.uniform(-3, 3, agegroup)
        probs = np.random.dirichlet(np.ones(agegroup), size=1)[0]
        
        result = []
        
        for center, prob in zip(centers,probs):
            
            n_group = int(samples * prob)
            
            a, b = (10 - center)/std, (100 - center)/std
            
            tmp = truncnorm.rvs(a,b, loc=center, scale=std, size=n_group)
            
            result.extend(tmp)
            
        rest = samples - len(result)
        
        if rest > 0:
            
            rest_data = self.__simple_random_age(rest, std)
        
        result = np.round(result).astype(int)  
        result = pd.DataFrame({'age': result})
        
        if rest_data is not None:
            result = pd.concat([result, rest_data])
            
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result
    
    def date_features(self, samples, year=2025):
        
        start_date = pd.Timestamp(f'{year}-01-01')
        end_date = pd.Timestamp(f'{year}-12-22')
        
        random_days = np.random.randint(0, (end_date - start_date).days + 1, samples)
        dates = start_date + pd.to_timedelta(random_days, unit='D')
        final = pd.DataFrame()
        final['arrival_date'] = dates
        final['departure_date'] = dates + pd.to_timedelta(7, unit='D')
        return final
    
    def __simple_random_service(self, samples, choices, probs):
        
        result = np.random.choice(a=choices, size=samples, p=probs)
        
        return pd.DataFrame({'service': result})
        
    def random_service(self, samples):
        
        choices = ['surgery', 'general_medicine', 'emergency', 'ICU']
        probs = np.random.dirichlet(np.ones(4), size=1)[0]
        
        result = []
        
        for choice, prob in zip(choices, probs):
            
            size = int(prob * samples)
            tmp = np.full(size, choice)
            
            result.extend(tmp)
            
        rest = samples - len(result)
        
        if rest > 0:
            rest_data = self.__simple_random_service(rest, choices, probs)
            
        result = pd.DataFrame({'service': result})
        
        if rest_data is not None:
            result = pd.concat([result, rest_data])
        
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result 
    
    def __simple_random_satisfaction(self, samples, std):
        
        center = np.random.uniform(10, 90, 1)
        
        a, b = (10 - center)/ std, (100 - center)/std 
        
        final = truncnorm.rvs(a,b, loc=center, scale=std, size=samples)
        
        final = pd.DataFrame({'satisfaction': final})
        final = final.sample(frac=1).reset_index(drop=True)
        
        return final
    
    def random_satisfaction(self, samples, std=5):
        
        groups = np.random.randint(5, 8)
        
        centers = np.linspace(10, 90, groups) + np.random.uniform(-3, 3, groups)
        probs = np.random.dirichlet(np.ones(groups), size=1)[0]
        
        result = []
        
        for center, prob in zip(centers,probs):
            
            n_group = int(samples * prob)
            
            a, b = (10 - center)/std, (100 - center)/std
            
            tmp = truncnorm.rvs(a,b, loc=center, scale=std, size=n_group)
            
            result.extend(tmp)
            
        rest = samples - len(result)
        
        if rest > 0:
            rest_data = self.__simple_random_satisfaction(rest, std)
            
        result = pd.DataFrame({'satisfaction': result})
        
        if rest_data is not None:
            result = pd.concat([result, rest_data])
        
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result
    
    