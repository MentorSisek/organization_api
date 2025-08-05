from sqlalchemy import ARRAY, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class Organization(Base):
	__tablename__ = 'organizations'

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	name: Mapped[str] = mapped_column(String, nullable=False)
	phones: Mapped[list[str]] = mapped_column(ARRAY(String))
	building_id: Mapped[int] = mapped_column(
		Integer, ForeignKey('buildings.id'), nullable=False
	)

	building = relationship('Building', back_populates='organizations')

	organization_activities = relationship(
		'OrganizationActivity',
		back_populates='organization',
		lazy='selectin',
		overlaps='activities',
	)
	activities = relationship(
		'Activity',
		secondary='organization_activities',
		lazy='selectin',
		overlaps='organization_activities',
	)

	def __repr__(self):
		return f'Organization(id={self.id}, name={self.name}, phones={self.phones}, building={self.building}, activities={self.activities})'
