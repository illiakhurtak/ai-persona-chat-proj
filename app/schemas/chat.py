from pydantic import BaseModel, Field, field_validator, field_serializer, model_validator, ConfigDict, field_serializer
from datetime import datetime


class Persona(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Persona Name")


# User request
class MessageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    user_id: str = Field(..., min_length=3, max_length=50)
    message: str = Field(..., min_length=3, max_length=2000)
    persona: Persona

    @field_validator('message')
    @classmethod
    def check_message(cls, value: str) -> str:
        if not value.replace(" ", "").strip():
            raise ValueError("Message cant be blank")
        return value
    
    @model_validator(mode='after')
    def check_business_logic(self):
        if self.user_id == "test_user" and self.persona.name == "Стелла":
            raise ValueError("Test user cant speak with Stella")
        return self
# Те, що наш сервер буде віддавати назад
class MessageResponse(BaseModel):
    reply: str
    timestamp: datetime = Field(default_factory=datetime.now)

    @field_serializer('timestamp')
    def serialize_timestamp(self, dt: datetime, _info):
        return dt.strftime("%d.%m.%Y %H:%M:%S")