from fastapi import Header, HTTPException

API_TOKEN = "mysecrettoken123"  # 之後可以放 config

def verify_token(authorization: str = Header(None)):
    if authorization != f"Bearer {API_TOKEN}":
        raise HTTPException(status_code=401, detail="Invalid or missing token")

