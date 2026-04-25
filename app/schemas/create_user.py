from pydantic import BaseModel



class UserDetail(BaseModel):
    username:str
    password:str

class CreatedUser(BaseModel):
    username:str
    message:str