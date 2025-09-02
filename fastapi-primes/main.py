from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, conint
from typing import List

# Δημιουργία εφαρμογής FastAPI
app = FastAPI(
    title="Prime Factorization API",
    description="Αυτό το API υπολογίζει τους πρώτους παράγοντες των αριθμών που δέχεται.",
    version="1.0.0"
)

# Basic Authentication
security = HTTPBasic()
VALID_USERNAME = "admin"
VALID_PASSWORD = "password"

def authenticate_user(credentials: HTTPBasicCredentials = Depends(security)):
    """Ελέγχει αν ο χρήστης είναι αυθεντικοποιημένος."""
    if credentials.username != VALID_USERNAME or credentials.password != VALID_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

@app.get("/", summary="Επιστρέφει μήνυμα επιβεβαίωσης ότι το API λειτουργεί.")
async def root():
    """Βασικό endpoint που επιστρέφει ένα μήνυμα επιβεβαίωσης."""
    return {"message": "Hello, this is the FastAPI Prime Factorization API!"}

class RequestObject(BaseModel):
    """
    Το request πρέπει να περιέχει μια λίστα από αριθμούς (μεταξύ 2 και 99) για να υπολογιστούν οι πρώτοι παράγοντες.
    """
    input_numbers: List[conint(gt=1, lt=100)]

class ResponseItem(BaseModel):
    """Αντικείμενο που επιστρέφει το API για κάθε αριθμό, περιέχει τον αριθμό και τους πρώτους παράγοντες του."""
    input_number: int
    prime_factors: List[int]

class ResponseObject(BaseModel):
    """Το αντικείμενο που περιέχει το τελικό αποτέλεσμα της επεξεργασίας των αριθμών."""
    result: List[ResponseItem]

def prime_factors(number: int):
    """Υπολογίζει τους πρώτους παράγοντες ενός αριθμού."""
    factors = []
    i = 2
    while i <= number:
        if number % i == 0:
            factors.append(i)
            number //= i
        else:
            i += 1
    return factors

@app.post("/primes/", response_model=ResponseObject, summary="Υπολογίζει τους πρώτους παράγοντες των αριθμών.", dependencies=[Depends(authenticate_user)])
async def primes(request_object: RequestObject):
    """
    Υπολογίζει τους πρώτους παράγοντες μιας λίστας από αριθμούς και επιστρέφει το αποτέλεσμα.
    
    - **input_numbers**: Μια λίστα από ακέραιους αριθμούς (2-99).
    - **Επιστρέφει**: Μια λίστα από αριθμούς και τους πρώτους παράγοντές τους.
    """
    return ResponseObject(
        result=[
            ResponseItem(
                input_number=num,
                prime_factors=prime_factors(num)
            ) for num in request_object.input_numbers
        ]
    )
