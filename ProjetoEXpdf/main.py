from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from pydantic import BaseModel
from datetime import datetime
import sqlite3
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
conn = sqlite3.connect("leads.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    data_criacao TEXT
)
""")
conn.commit()
class Lead(BaseModel):
    nome: str
    telefone: str
@app.post("/lead")
def receber_lead(lead: Lead):
    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO leads (nome, telefone, data_criacao) VALUES (?, ?, ?)",
        (lead.nome, lead.telefone, data)
    )
    conn.commit()
    return {"status": "sucesso", "nome": lead.nome}
@app.get("/leads")
def listar_leads():
    cursor.execute("SELECT * FROM leads")
    dados = cursor.fetchall()
    return [{"id": l[0], "nome": l[1], "telefone": l[2], "data_criacao": l[3]} for l in dados]