from fastapi import APIRouter
from models import Invoice

router = APIRouter(tags = ['Invoices']) #Es igual que agregar el tags al decorador

#endpoint para crear una factura
@router.post("/invoice")
async def create_invoice(invoice_data: Invoice):
    return invoice_data
