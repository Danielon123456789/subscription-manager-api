from pydantic import BaseModel, Field
from datetime import datetime
from app.models.invitation import StatusInvitation


class InvitationCreate(BaseModel):
    email: str


class InvitationRegister(BaseModel):
    password: str = Field(min_length=8, max_length=255)


class InvitationResponse(BaseModel):
    id: int
    group_id: int
    status: StatusInvitation
    created_at: datetime
    expires_at: datetime

    model_config = {"from_attributes": True}
