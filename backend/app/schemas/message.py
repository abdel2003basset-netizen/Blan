from pydantic import BaseModel

class MessageBase(BaseModel):
	content: str

class MessageCreate(MessageBase):
	pass

class MessageRead(MessageBase):
	id: int

	class Config:
		from_attributes = True
