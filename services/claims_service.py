from typing import Optional, List
from fastapi import HTTPException, status
from repositories.claims_repository import claims_repository
from models.schemas import ClaimCreate, ClaimResponse, StatusUpdate
from models.enums import ClaimStatus


STATUS_FLOW = (
    ClaimStatus.OPEN,
    ClaimStatus.IN_REVIEW,
    ClaimStatus.APPROVED,
    ClaimStatus.PAID,
)

STATUS_INDEX = {
    status: index
    for index, status in enumerate(STATUS_FLOW)
}


class ClaimsService:
    def __init__(self, repository):
        self.repository = repository

    def validate_status_transition(
        self,
        current_status: ClaimStatus,
        new_status: ClaimStatus,
    ) -> bool:
        current_index = STATUS_INDEX.get(current_status)
        new_index = STATUS_INDEX.get(new_status)

        if current_index is None or new_index is None:
            return False

        return new_index >= current_index

    async def get_claim(self, claim_id: str) -> ClaimResponse:
        claim = await self.repository.get_by_id(claim_id)
        if not claim:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Claim not found",
            )

        return claim

    async def get_all_claims(
        self,
        status: Optional[ClaimStatus] = None,
    ) -> List[ClaimResponse]:
        return await self.repository.get_all(status)

    async def create_claim(self, claim_data: ClaimCreate) -> ClaimResponse:
        return await self.repository.create(claim_data)

    async def update_claim_status(
        self,
        claim_id: str,
        status_update: StatusUpdate,
    ) -> ClaimResponse:
        claim = await self.repository.get_by_id(claim_id)
        if not claim:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Claim not found",
            )

        if not self.validate_status_transition(
            claim.status,
            status_update.status,
        ):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=(
                    f"Invalid status transition "
                    f"from {claim.status} to {status_update.status}"
                ),
            )

        updated_claim = await self.repository.update_status(
            claim_id,
            status_update.status,
        )

        if not updated_claim:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Claim status update invariant violated",
            )

        return updated_claim


claims_service = ClaimsService(claims_repository)
