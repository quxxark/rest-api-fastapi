from datetime import date, datetime
from pydantic import BaseModel, Field
from .enums import ClaimStatus


class BaseSchema(BaseModel):
    model_config = {
        "from_attributes": True,
    }


class ClaimBase(BaseSchema):
    policyNumber: str = Field(
        description="Insurance policy number"
    )
    claimantName: str = Field(
        description="Name of the claimant"
    )
    damageDate: date = Field(
        description="Date when damage occurred"
    )
    lossDescription: str = Field(
        description="Description of the loss"
    )


class ClaimCreate(ClaimBase):
    status: ClaimStatus = Field(
        default=ClaimStatus.OPEN,
        description="Claim status",
    )


class StatusUpdate(BaseSchema):
    status: ClaimStatus = Field(
        description="New claim status"
    )


class ClaimResponse(ClaimBase):
    id: str = Field(
        description="Unique claim identifier"
    )
    status: ClaimStatus = Field(
        description="Claim status"
    )
    createdAt: datetime = Field(
        description="Creation timestamp"
    )
    updatedAt: datetime = Field(
        description="Last update timestamp"
    )
