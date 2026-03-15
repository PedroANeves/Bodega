from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src import crud
from src.dependencies import get_db

router = APIRouter(tags=["Reports"])


@router.get("/sales_report/")
def sales_report_endpoint(db: Session = Depends(get_db)):
    report = crud.get_sales_report(db)
    return report
