from fastapi import FastAPI
from fastapi.responses import JSONResponse
import secrets
import string

app = FastAPI(title="Password Generator API", description="API para generar contraseñas seguras")

def generate_password(length: int = 12, use_special_chars: bool = True):
    characters = string.ascii_letters + string.digits
    if use_special_chars:
        characters += string.punctuation  
    return ''.join(secrets.choice(characters) for _ in range(length))  

@app.get("/generate-password")  
def get_password(length: int = 12, special_chars: bool = True):
    password = generate_password(length, special_chars)
    return JSONResponse(content={"password": password})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 