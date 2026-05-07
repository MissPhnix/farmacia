from fastapi import FastAPI
from sqlalchemy import create_engine, Column, String, Integer, LocalDate, Text, ForeignKey, PrimaryKeyConstraint, LocalDateTime, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

app = FastAPI()

database_url = "jdbc:postgresql://localhost:5432/postgres"

engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind=engine)
Base = declarative_base()

class Medicamento(Base):
    __tablename__ = "medicamento"
    id = Column(Integer, primary_key = True, nullable=False)
    nome = Column(String(50), nullable = False)
    lote = Column(Integer, nullable = False)
    validade = Column(LocalDate, nullable = False)
    tipo = Column(String(30), nullable = False)
    condicoes_armazenamento = Column(Text, nullable = False)
    estoque = Column(Integer,nullable = False)

class Operacoes(Base):
    __tablename__ = "operacoes"
    id = Column(Integer, primary_key = True,nullable = False)
    nome_responsavel = Column(String(60),nullable = False)
    nome_cliente = Column(String(60),nullable = False)
    data_op = Column(LocalDate,nullable = False)
    tipo = Column(Boolean,nullable = False)
    medicamento_id = Column(Integer, ForeignKey ("medicamento.id"), nullable = False)

class ModelMedicamento(BaseModel):
    id: str
    nome: str
    lote: str
    validade: str
    tipo: str
    condicoes_armazenamento: str
    estoque: str
    model_config = {"from_attributes": True}

class ModelOperacoes(BaseModel):
    id: str
    nome_responsavel: str
    nome_cliente: str
    data_op: str
    tipo: str
    medicamento_id: str
    model_config = {"from_attributes": True}

@app.post("/medicamentoCadastro")
def criarMedicamento(m: ModelMedicamento):
    conexao = SessionLocal()
    novoMedicamento = Medicamento(**m.dict())
    conexao.add(novoMedicamento)
    conexao.commit()
    conexao.refresh(novoMedicamento)
    conexao.close()
    return {"mensagem": "Medicamento cadastrado com sucesso!", "medicamento": ModelMedicamento.model_validate(novoMedicamento).dict()}

@app.get("/medicamento/lista")
def listarMedicamentos():
    conexao = SessionLocal()
    medicamentos = conexao.query(Medicamento).all()
    conexao.close()
    return{"medicamentos": [ModelMedicamento.model_validate(u).dict() for m in medicamentos]}

@app.get("/medicamento/id")
def buscarMedicamento(id: str):
    conexao = SessionLocal()
    m = conexao.query(Medicamento).filter(Medicamento.id == id).first()
    conexao.close()
    if m:
        return{"medicamentos": ModelMedicamento.model_validate(m).dict()}
    return {"mensagem": "Medicamento não encontrado."}

@app.post("/operacaoCadastro")
def criarOperacao(o: ModelOperacoes):
    conexao = SessionLocal()
    novaOperacao = Operacoes(**o.dict())
    conexao.add(novaOperacao)
    conexao.commit()
    conexao.refresh(novaOperacao)
    conexao.close()
    return {"mensagem": "Operação cadastrada com sucesso!", "operacao": ModelMedicamento.model_validate(novaOperacao).dict()}

@app.get("/operacao/lista")
def listarOperacoes():
    conexao = SessionLocal()
    operacoes = conexao.query(Operacoes).all()
    conexao.close()
    return{"medicamentos": [ModelMedicamento.model_validate(o).dict() for o in operacoes]}

@app.get("/operacao/id")
def buscarOperacoes(id: str):
    conexao = SessionLocal()
    o = conexao.query(Operacoes).filter(Operacoes.id == id).first()
    conexao.close()
    if o:
        return{"operacoes": ModelOperacoes.model_validate(o).dict()}
    return {"mensagem": "Operação não encontrada."}