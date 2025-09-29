from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import datetime
from enum import Enum
import re

class Role(str, Enum):
    # Mengubah nilai Enum
    ADMIN = "admin"
    STAFF = "staff"

class UserBase(BaseModel):
    # Mengubah penamaan field
    user_name: str = Field(min_length=6, max_length=15, pattern=r'^[a-z0-9]+$') 
    user_email: EmailStr 
    user_role: Role

class UserCreate(UserBase):
    user_password: str = Field(min_length=8, max_length=20)

    # Custom validator untuk password yang kompleks
    @field_validator('user_password')
    def validate_password(cls, value): # Mengubah 'v' menjadi 'value'
        # Harus mengandung alfanumerik dan hanya ! atau @
        if not re.match(r'^[a-zA-Z0-9!@]+$', value):
            raise ValueError('Password must only contain alphanumeric characters and the special characters ! or @.')
        # Cek syarat minimal
        if not re.search(r'[A-Z]', value): # 1 huruf kapital
            raise ValueError('Password must contain at least one uppercase letter.')
        if not re.search(r'[a-z]', value): # 1 huruf kecil
            raise ValueError('Password must contain at least one lowercase letter.')
        if not re.search(r'[0-9]', value): # 1 angka
            raise ValueError('Password must contain at least one digit.')
        if not re.search(r'[!@]', value): # 1 karakter khusus
            raise ValueError('Password must contain at least one special character (! or @).')
        return value

class UserInDB(UserBase):
    # Mengubah penamaan field
    user_id: int
    hashed_pass_word: str 
    created_date: datetime 
    updated_date: datetime 

class UserResponse(UserBase):
    # Mengubah penamaan field
    user_id: int
    created_date: datetime
    updated_date: datetime