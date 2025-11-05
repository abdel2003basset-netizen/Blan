from pydantic import BaseModel

class ArtisanBase(BaseModel):
	name: str
	trade: str | None = None

class ArtisanCreate(ArtisanBase):
	pass

class ArtisanRead(ArtisanBase):
	id: int

	class Config:
		from_attributes = True
