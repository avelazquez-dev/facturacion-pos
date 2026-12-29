from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Facturacion POS API")

facturas_db = []

class FacturaCreate(BaseModel):
  cliente: str
  total: float

@app.get("/health")
def health():
  return{"status": "ok"}

@app.post("/facturas")
def crear_factura(factura: FacturaCreate):
  facturas_db.append(factura)
  return{"id": 1, "estado": "emitida", "data": factura}

@app.get("/facturas")
def listar_facturas():
  return facturas_db

