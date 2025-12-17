from typing import Dict, Optional
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRET_KEY = "2e998c7dd63e42e88cb7f7c9e9e57236c44fd98872ec4fba9b2dc349f7d3c210e4723bd8c4e9430b9e9ef1f7f35c91a9"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_DAYS = 2

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") #A tool from passlib that manages hashing and verifying passwords.
                                                                  #schemes=["bcrypt"]	We’re telling it: “Use bcrypt as our algorithm for hashing passwords.” (bcrypt is secure and widely trusted.)
                                                                  #deprecated="auto"	If we change our algorithm in the future, this will help it automatically detect old hashes and re-hash them with the new one when users log in.
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token: str) -> Optional[Dict]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
