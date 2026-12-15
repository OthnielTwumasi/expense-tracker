from sqlmodel import SQLModel, Field,create_engine
from datetime import date

class Category(SQLModel, table = True):
    id:int|None = Field(default =None, primary_key=True)
    name:str
    
class Expense(SQLModel, table = True):
    id:int|None = Field(default=None,primary_key=True)
    name:str
    amount:float
    category_id:int = Field(foreign_key="category.id")
    spend_date:date = Field(default_factory=date.today)
    
    

engine = create_engine("sqlite:///expenses.db", echo=True)

SQLModel.metadata.create_all(engine)
    