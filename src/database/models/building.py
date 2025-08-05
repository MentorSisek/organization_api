from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Building(Base):
	__tablename__ = 'buildings'

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	address: Mapped[str] = mapped_column(String, nullable=False)
	latitude: Mapped[float] = mapped_column(Float, nullable=False)  # широта
	longitude: Mapped[float] = mapped_column(Float, nullable=False)  # долгота

	organizations = relationship('Organization', back_populates='building')

	def __repr__(self):
		return f'Building(id={self.id}, address={self.address}, latitude={self.latitude}, longitude={self.longitude})'
