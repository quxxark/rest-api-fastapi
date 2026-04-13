from typing import Optional, List
from fastapi import APIRouter, Query, status
from typing_extensions import Annotated
from models.schemas import ClaimCreate, ClaimResponse, StatusUpdate
from models.enums import ClaimStatus
from services.claims_service import claims_service


router = APIRouter()

@router.post(
    "/",
    response_model=ClaimResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new claim",
    description="Create a new insurance claim with status defaulting to OPEN",
)
async def create_claim(claim_data: ClaimCreate) -> ClaimResponse:
    return await claims_service.create_claim(claim_data)

@router.get(
    "/{claim_id}",
    response_model=ClaimResponse,
    summary="Get claim by ID",
    description="Retrieve a specific claim by its ID",
)
async def get_claim(claim_id: str) -> ClaimResponse:
    return await claims_service.get_claim(claim_id)

@router.patch(
    "/{claim_id}",
    response_model=ClaimResponse,
    summary="Update claim status",
    description="Update the status of a claim (OPEN → IN_REVIEW → APPROVED → PAID)",
)
async def update_claim_status(
    claim_id: str,
    status_update: StatusUpdate,
) -> ClaimResponse:
    return await claims_service.update_claim_status(claim_id, status_update)

@router.get(
    "/",
    response_model=List[ClaimResponse],
    summary="List claims",
    description="Get list of claims with optional status filter",
)
async def list_claims(
    status: Annotated[
        Optional[ClaimStatus],
        Query(description="Filter claims by status"),
    ] = None,
) -> List[ClaimResponse]:
    return await claims_service.get_all_claims(status)
