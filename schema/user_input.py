from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated, Optional
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from config.city_tier import tier1_cities, tier2_cities

app = FastAPI()


## pydantic model to validate incomming data
class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt = 0, lt = 120, description='Age of the user')]
    weight: Annotated[float, Field(..., gt = 0, description='weight of the user')]
    height: Annotated[float, Field(..., gt = 0, lt = 2.5, description='Height of the user')]
    income_lpa:Annotated[float, Field(..., gt = 0, description='Age of the user in lpa')]
    smoker: Annotated[bool, Field(..., description='Is user a Smoker')]
    city: Annotated[str, Field(..., description='city of the user')]
    occupation:Annotated[Literal ['Student', 'Engineer', 'HR Executive', 'Designer',
       'Sales Executive', 'Data Analyst', 'Software Engineer', 'Manager',
       'Architect', 'Entrepreneur', 'Business Owner', 'Contractor',
       'Teacher', 'Factory Manager', 'Pensioner'], Field(..., description='occupation  of the user')]
    
    @field_validator('city')
    @classmethod
    def normalize_city(cls, v: str) -> str:
      v = v = v.strip().title()
      return v
    
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight/(self.height**2), 2)
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
          return "High"
        elif self.smoker or self.bmi > 25:
          return "Medium"
        else:
          return "Low"
        

    @computed_field
    @property
    def age_group(self) -> str:
       if self.age < 25:
        return "Young"
       elif self.age < 45:
        return "Adult"
       elif self.age < 60: 
        return "Middle_Aged"
       return "Senior"
    
    @computed_field
    @property
    def city_tier(self) -> int:
     if self.city in tier1_cities:
      return 1
     elif self.city in tier2_cities:
      return 2
     else: 
      return 3

       




