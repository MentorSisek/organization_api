from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, backref, mapped_column, relationship

from .base import Base


class Activity(Base):
	__tablename__ = 'activities'

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	name: Mapped[str] = mapped_column(String, nullable=False)
	parent_id: Mapped[int] = mapped_column(
		Integer, ForeignKey('activities.id'), nullable=True
	)

	organization_activities = relationship(
		'OrganizationActivity',
		back_populates='activity',
		lazy='selectin',
		overlaps='organizations',
	)

	parent = relationship(
		'Activity',
		remote_side=[id],
		backref=backref(
			'subactivities',
			lazy='selectin',
			cascade='all, delete-orphan',
		),
		lazy='selectin',
	)

	def __repr__(self):
		return f'Activity(id={self.id}, name={self.name})'
