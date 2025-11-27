from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from . import models, schemas

router = APIRouter()

# Create Bank
@router.post("/", response_model=schemas.BankDisplay)
def create_bank(bank: schemas.BankCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Bank).filter(models.Bank.name == bank.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Bank already exists")
    new_bank = models.Bank(name=bank.name)
    db.add(new_bank)
    db.commit()
    db.refresh(new_bank)
    return new_bank

# List Banks
@router.get("/", response_model=List[schemas.BankDisplay])
def list_banks(db: Session = Depends(get_db)):
    return db.query(models.Bank).all()

# Update Bank
@router.put("/{bank_id}", response_model=schemas.BankDisplay)
def update_bank(bank_id: int, bank: schemas.BankUpdate, db: Session = Depends(get_db)):
    db_bank = db.query(models.Bank).filter(models.Bank.id == bank_id).first()
    if not db_bank:
        raise HTTPException(status_code=404, detail="Bank not found")
    db_bank.name = bank.name
    db.commit()
    db.refresh(db_bank)
    return db_bank

# Delete Bank
@router.delete("/{bank_id}")
def delete_bank(bank_id: int, db: Session = Depends(get_db)):
    db_bank = db.query(models.Bank).filter(models.Bank.id == bank_id).first()
    if not db_bank:
        raise HTTPException(status_code=404, detail="Bank not found")
    db.delete(db_bank)
    db.commit()
    return {"detail": "Bank deleted successfully"}
