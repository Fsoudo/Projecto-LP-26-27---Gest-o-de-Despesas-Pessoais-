"""Mapeamento ORM : tabela 'movimentos'"""
from datetime import date

from sqlalchemy import CheckConstraint, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_colum

from models import Movimento

class Base(DeclarativeBase):
    pass

class MovimentoDB(Base):
    __tablename__ = "movimentos"
    __table_args__= (
        CheckConstraint("valor_centimos > 0"),
        CheckConstraint("tipo IN ('receita', 'despesa)"),
    )
    