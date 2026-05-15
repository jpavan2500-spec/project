from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os
import time

from ecc_security import ECCManager

app = FastAPI(title="E-Health Data Sharing API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ecc_manager = ECCManager()

# Mock Database for encrypted records
# [{ "id": "123", "patient_name": "Alice", "payload": { "ephemeral_public_key": ..., "nonce": ..., "ciphertext": ... } }]
db_records = []

class PatientData(BaseModel):
    patient_name: str
    age: float
    gender: str
    blood_type: str
    admission_type: str
    billing_amount: float

class EncryptedStorage(BaseModel):
    ephemeral_public_key: str
    nonce: str
    ciphertext: str

class DecryptRequest(BaseModel):
    record_id: str

class LoginRequest(BaseModel):
    role: str
    username: str
    password: str

@app.post("/api/login")
async def login_user(req: LoginRequest):
    """
    Mock password authentication for both roles.
    """
    if req.role == "doctor":
        if req.password == "doctor123":
            return {"status": "success", "message": "Logged in"}
        else:
            raise HTTPException(status_code=401, detail="Invalid Doctor password")
    elif req.role == "patient":
        if req.password == "patient123":
            return {"status": "success", "message": "Logged in"}
        else:
            raise HTTPException(status_code=401, detail="Invalid Patient password")
    
    raise HTTPException(status_code=400, detail="Invalid Role")

@app.post("/api/record")
async def create_secure_record(data: PatientData):
    """
    Simulates storing patient data securely. We encrypt the full JSON payload using ECC.
    """
    raw_data_string = data.json()
    encrypted_payload = ecc_manager.encrypt_data(raw_data_string)
    
    record_id = f"REC-{int(time.time()*1000)}"
    db_records.append({
        "id": record_id,
        "patient_name": data.patient_name,
        "payload": encrypted_payload
    })
    
    return {
        "status": "success",
        "message": "Data encrypted with ECC and transmitted to the database.",
        "record_id": record_id,
        "ecc_payload": encrypted_payload
    }

@app.get("/api/records")
async def get_secure_records():
    """
    Doctor uses this to fetch a list of all encrypted records in the system.
    Returns only the patient name, ID, and encrypted payloads (ciphertext).
    """
    return {
        "status": "success",
        "records": db_records
    }

@app.post("/api/decrypt")
async def decrypt_record(req: DecryptRequest):
    """
    Doctor uses this to decrypt a specific encrypted record using their ECC keys.
    """
    record = next((r for r in db_records if r["id"] == req.record_id), None)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    payload = record["payload"]
    try:
        plain_text = ecc_manager.decrypt_data(
            payload["ephemeral_public_key"], 
            payload["nonce"], 
            payload["ciphertext"]
        )
        return {
            "status": "success",
            "message": "ECC Decryption Successful",
            "data": plain_text
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Decryption failed: {str(e)}")

# Mount static files (React/HTML/CSS)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    index_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>Welcome to E-Health API. Static files not found.</h1>")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
