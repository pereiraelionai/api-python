from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from core.configs import settings

class ArtigoModel(settings.DB_BASE_MODEL):
    __tablename__ = 'artigos'

    id: int = Column(Integer, primary_key=True, autoincrement=True)
    titulo: str = Column(String(250))
    descricao: str = Column(String(500))
    url_fonte: str = Column(String(250))
    usuario_id: int = Column(Integer, ForeignKey('usuarios.id'))
    criador = relationship("UsuarioModel", back_populates="artigos", lazy="joined")
