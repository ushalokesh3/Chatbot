import os
from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app import auth, rag
from app.schemas import LoginRequest, Token, ChatRequest, ChatResponse
from typing import List

load_dotenv()

app = FastAPI(title="AI Test Automation Chatbot - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/auth/login", response_model=Token)
def login(body: LoginRequest):
    if not auth.authenticate_user(body.username, body.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.create_access_token(subject=body.username)
    return {"access_token": token, "token_type": "bearer"}


@app.post("/upload")
def upload_file(file: UploadFile = File(...), current_user: str = Depends(auth.get_current_user)):
    # Save temp and process
    save_dir = os.path.join(os.getcwd(), "uploads")
    os.makedirs(save_dir, exist_ok=True)
    target = os.path.join(save_dir, file.filename)
    with open(target, "wb") as f:
        f.write(file.file.read())

    result = rag.process_upload(target, collection=current_user)
    return {"status": "processed", "detail": result}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, current_user: str = Depends(auth.get_current_user)):
    res = rag.answer_query(req.query, collection=current_user)
    return ChatResponse(answer=res.get("answer", ""), sources=res.get("sources", []))


@app.get("/search")
def search(q: str, current_user: str = Depends(auth.get_current_user)):
    docs = rag.retrieve_context(q, collection=current_user)
    return {"results": docs}
