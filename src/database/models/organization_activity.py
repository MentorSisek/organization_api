from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from .base import Base


class OrganizationActivity(Base):
	__tablename__ = 'organization_activities'

	organization_id = Column(Integer, ForeignKey('organizations.id'), primary_key=True)
	activity_id = Column(Integer, ForeignKey('activities.id'), primary_key=True)

	organization = relationship(
		'Organization', back_populates='organization_activities', overlaps='activities'
	)
	activity = relationship(
		'Activity', back_populates='organization_activities', overlaps='activities'
	)
