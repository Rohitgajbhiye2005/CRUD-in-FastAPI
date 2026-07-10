from pydantic import BaseModel

class Book(BaseModel):
    id:int
    title:str
    author:str
    publisher:str
    published_date:str
    page_count:int    
    language:str



class Updated_Book_Model(BaseModel):
    title:str
    author:str
    publisher:str
    published_date:str
    page_count:int    
    language:str

