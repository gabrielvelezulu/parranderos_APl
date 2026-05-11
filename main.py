from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Conexión al servidor MongoDB de la universidad
client = MongoClient("mongodb://ISIS2304D15202610:YLs2h9KWRe2S@157.253.236.88:8087")
db = client["ISIS2304D15202610"]


@app.get("/")
def inicio():
    return {"estado": "API funcionando correctamente"}


# ─── PUNTO 6: GET comentarios de un bar ───────────────────────────────────────
@app.get('/bares/{bar_id}/comentarios')
def get_comentarios(bar_id: int):
    comentarios = list(db.comentarios_bares.find({"bar_id": bar_id}, {"_id": 0}))
    return comentarios


# ─── PUNTO 7: POST comentario en un bar ───────────────────────────────────────
@app.post('/bares/{bar_id}/comentarios')
def post_comentario(bar_id: int, datos: dict):
    datos['bar_id'] = bar_id
    datos['fecha']  = datetime.now().isoformat()
    db.comentarios_bares.insert_one(datos)
    datos.pop('_id', None)  
    return {'mensaje': 'Comentario guardado'}


# ─── PUNTO 8: GET eventos de un bar ───────────────────────────────────────────
@app.get('/bares/{bar_id}/eventos')
def get_eventos(bar_id: int):
    eventos = list(db.eventos.find({"bar_id": bar_id}, {"_id": 0}))
    return eventos


# ─── PUNTO 9: POST evento en un bar ───────────────────────────────────────────
@app.post('/bares/{bar_id}/eventos')
def post_evento(bar_id: int, datos: dict):
    datos['bar_id'] = bar_id
    datos['fecha_creacion'] = datetime.now().isoformat()
    db.eventos.insert_one(datos)
    datos.pop('_id', None)  
    return {'mensaje': 'Evento guardado'}