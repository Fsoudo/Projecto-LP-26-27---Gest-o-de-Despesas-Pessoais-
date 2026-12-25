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
    
    numero: Mapped[int] = mapped_column(primary_key=True) #ordem de inserção
    id: Mapped[int] = mapped_column(string(36), unique=True)
    data: Mapped[date]
    tipo: Mapped[str] = mapped_column(string(7))
    categoria: Mapped[str] = mapped_column(string(20))
    descricao: Mapped[str]
    valor_centimos: Mapped[int]

    def atualizar_de(self, m):
        self.id = m.id
        self.data = date.fromisocalendar(m.data)
        self.tipo = m.tipo
        self.categoria = m.categoria
        self.descricao = m.descricao
        self.valor_centimos = roudo(m.valor *100)

    def para_dominio(sefl):
        return Movimentos(self.data.isoformat(),self.tipo, self.categoria, self.descricao, self.valor_centimos / 100, id=self.id)