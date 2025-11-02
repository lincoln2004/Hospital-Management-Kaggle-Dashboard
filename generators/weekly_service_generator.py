import pandas as pd 
import numpy as np 
import scipy.stats as st
from datetime import date

class WeeklyService_Generator:
    
    def generate_weekly_data(self,patients:pd.DataFrame, samples, year=2025, std=3):
        
        week = self.random_week(samples, year)
        service = self.random_service(samples)
        beds_and_patients_request = self.random_beds_and_request(samples, std)
        
        if patients is not None:
            tmp = patients.copy()
            tmp['week'] = tmp['arrival_date'].dt.isocalendar().week
            patients_selected = tmp[ tmp['week'].isin(week['week']) ]
            
            satisfaction = patients_selected.groupby('week')['satisfaction'].median().reset_index()
            
            fill_na_satistaction = satisfaction['satisfaction'].mean()
            
            satisfaction = week.merge(satisfaction, on='week', how='left')[['satisfaction']]
            satisfaction['satisfaction'] = satisfaction['satisfaction'].fillna(fill_na_satistaction)
            
            final = pd.concat([week, service, beds_and_patients_request, satisfaction], axis=1)
            return final.sample(frac=1).reset_index(drop=True)
        
        final = pd.concat([week, service, beds_and_patients_request], axis=1)
        return final.sample(frac=1).reset_index(drop=True)
    
    def random_week(self, samples, year=2025):
        
        size = date(year, 12,28).isocalendar().week
        
        probs = np.random.dirichlet(np.ones(size), size=1)[0]
        
        result = np.random.choice(a=range(1,(size + 1)), size=samples, p=probs)
        
        return pd.DataFrame({'week': result, 'year': np.full(samples, year)}).sample(frac=1).reset_index(drop=True)
    
    def random_service(self, samples):
        
        choices = ['emergency', 'surgery', 'general_medicine', 'ICU']
        prob = np.random.dirichlet(np.ones(4), size=1)[0]
        
        result = np.random.choice(a=choices, size=samples, p=prob)
        
        return pd.DataFrame({'service': result}).sample(frac=1).reset_index(drop=True)
    
    def random_beds_and_request(self, samples, std=3):
        
        groups = np.random.randint(3,8)
        
        centers = np.linspace(20, 110, groups) + np.random.uniform(-3, 3, groups)
        probs = np.random.dirichlet(np.ones(groups), size=1)[0]
        
        beds = []
        
        for center, prob in zip(centers,probs):
            
            n_group = int(samples * prob)
            
            a, b = (10 - center)/std, (100 - center)/std
            
            tmp = st.truncnorm.rvs(a,b, loc=center, scale=std, size=n_group)
            
            beds.extend(tmp)
            
        rest = samples - len(beds)
        
        if rest > 0:
            a, b = (10 - 50)/std, (100 - 50)/std
            tmp = st.truncnorm.rvs(a, b, loc=50, scale=std, size=rest)
            beds.extend(tmp)
            
        beds = np.round(beds).astype(int)    
            
        requests = np.round( beds * np.random.uniform(1, 2, size=samples)).astype(int)
        
        admitted_ratio = np.random.uniform(0.4, 0.9, size=samples)
        admitted = np.minimum( np.round(requests * admitted_ratio), beds).astype(int)
        
        refused = requests - admitted
            
        result = pd.DataFrame({'available_beds': beds, 'patient_request': requests,'patient_admitted': admitted, 'patient_refused': refused})
        result = result.sample(frac=1).reset_index(drop=True)
        
        return result
        
        
    
    