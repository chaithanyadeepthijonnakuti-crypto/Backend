class SignupSchema(BaseModel):
    fullname: str
    phone: str
    email: str
    password: str