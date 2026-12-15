from fastapi import FastAPI,Request,Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select
from db import Category,engine,Expense
from datetime import date


app = FastAPI()
template = Jinja2Templates(directory="templates")

@app.get("/")
def home(request:Request):
    return template.TemplateResponse(request, "index.html")

@app.get("/expenses")
def expense_form_page(request:Request):
    with Session(engine) as session:
        all_categories = session.exec(select(Category)).all()
    return template.TemplateResponse(request, "addexpense.html", {"categories":all_categories})

@app.post("/expenses")
def add_an_expense(name:str=Form(), amount:float=Form(),category:int=Form(),date:date=Form()):
    with Session(engine) as session:
        expense = Expense(name=name,amount = amount, category_id = category,spend_date =date )
        session.add(expense)
        session.commit()
        session.refresh(expense)
    return RedirectResponse(status_code=303, url ="/expense_list")

@app.get("/expense_list")
def get_all_expenses(request:Request):
    with Session(engine) as session:
        all_expenses = session.exec(select(Expense)).all()
    return template.TemplateResponse(request,"allexpenses.html",{"expenses":all_expenses})


@app.get("/categories")
def get_all_categories(request:Request):
   return template.TemplateResponse(request,"addcategory.html")

@app.post("/categories")
def add_a_category(name:str = Form()):
    category = Category(name=name)
    with Session(engine) as session:
        session.add(category)
        session.commit()
        session.refresh(category)
    return RedirectResponse(status_code=303, url="/")
        
    