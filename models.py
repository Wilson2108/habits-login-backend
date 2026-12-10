from pydantic import AliasChoices, BaseModel, EmailStr, Field

class UserRegister(BaseModel):
    firstName: str = Field(validation_alias=AliasChoices("firstName", "first_name"))
    lastName: str = Field(validation_alias=AliasChoices("lastName", "last_name"))
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str
