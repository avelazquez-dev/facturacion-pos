from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(tittle="Facturacion POS API")

class FacturaCreate(BaseModel):
  cliente: str
  total: float

@app.get("/health")
def health():
  return{"status": "ok"}

@app.post("/facturas")
def crear_factura(factura: FacturaCreate):
  return{"id": 1, "estado": "emitida", "data": factura}

