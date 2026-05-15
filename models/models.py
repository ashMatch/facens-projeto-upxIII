# from . import db


# class Clientes(db.Model):
#     __tablename__ = 'clientes'
#     id = db.Column(db.Integer, primary_key=True)
#     nome = db.Column(db.String(100), unique=True)
#     endereco = db.Column(db.String(200))
#     telefone = db.Column(db.String(20))
#     area_paineis = db.Column(db.Float)
#     tipo_tracking = db.Column(db.Enum('fixo','single','dual'))

# class Clima(db.Model):
#     __tablename__ = 'clima'
#     # chave composta: cliente + data
#     cliente = db.Column(db.String(100), primary_key=True)
#     data = db.Column(db.Date, primary_key=True)
#     temperatura = db.Column(db.Float)
#     radiacao = db.Column(db.Float)  # MJ/m²/dia

# class Paineis(db.Model):
#     __tablename__ = 'paineis'
#     data = db.Column(db.Date, primary_key=True)
#     cliente_id = db.Column(db.Integer, primary_key=True)
#     energia_real = db.Column(db.Float)
