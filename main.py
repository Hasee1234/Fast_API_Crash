from fastapi import FastAPI#core framework on which API is built
from pydantic import BaseModel#used for data validation and structuring data models
from typing import List#used for type hinting, specifically for defining lists of items

app = FastAPI()#creating an instance of the FastAPI class, which will be our main application object
class Tea(BaseModel):#defining a data model for a tea item using Pydantic's BaseModel
    id: int#the unique identifier for the tea, which is an integer
    name: str#the name of the tea, which is a string
    origin: str#the origin of the tea, which is a string

teas:List[Tea] = []#creating an empty list to store tea items

@app.get("/")
def read_root():#defining a route for the root URL ("/") that returns a welcome message
    return {"message": "Welcome to the Tea API!"}

@app.get("/teas")
def get_teas():#defining a route for the URL "/teas" that returns the list of teas
    return teas

@app.post("/teas")
def add_tea(tea: Tea):#defining a route for the URL "/teas" that allows adding a new tea item to the list
    teas.append(tea)#adding the new tea item to the teas list
    return tea#returning the added tea item as a response

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):#defining a route for the URL "/teas/{tea_id}" that allows updating an existing tea item based on its ID
    for index, tea in enumerate(teas):#iterating through the teas list to find the tea item with the specified ID
        if tea.id == tea_id:#if a tea item with the matching ID is found
            teas[index] = updated_tea#update the tea item in the list with the new data
            return updated_tea#return the updated tea item as a response
    return {"error": "Tea not found"}#if no tea item with the specified ID is found, return an error message

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):#defining a route for the URL "/teas/{tea_id}" that allows deleting a tea item based on its ID
    for index, tea in enumerate(teas):#iterating through the teas list to find the tea item with the specified ID
        if tea.id == tea_id:#if a tea item with the matching ID is found
           deleted= teas.pop(index)#remove the tea item from the list and store it in a variable
           return deleted#return the deleted tea item as a response
    return {"error": "Tea not found"}#if no tea item with the specified ID is found, return an error message    