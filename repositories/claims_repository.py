from datetime import datetime, timezone
from typing import Optional, Dict, List
from uuid import uuid4
from models.schemas import ClaimCreate, ClaimResponse
from models.enums import ClaimStatus


class ClaimsRepository:
    def __init__(self):
        self._claims: Dict[str, dict] = {}

    async def get_all(
        self,
        status: Optional[ClaimStatus] = None,
    ) -> List[ClaimResponse]:
        if status is None:
            return [
                ClaimResponse.model_validate(claim)
                for claim in self._claims.values()
            ]

        return [
            ClaimResponse.model_validate(claim)
            for claim in self._claims.values()
            if claim["status"] == status
        ]

    async def get_by_id(self, claim_id: str) -> Optional[ClaimResponse]:
        claim = self._claims.get(claim_id)
        if not claim:
            return None

        return ClaimResponse.model_validate(claim)

    async def create(self, claim_data: ClaimCreate) -> ClaimResponse:
        claim_id = str(uuid4())
        now = datetime.now(timezone.utc)

        claim = {
            "id": claim_id,
            **claim_data.model_dump(),
            "createdAt": now,
            "updatedAt": now,
        }

        self._claims[claim_id] = claim
        return ClaimResponse.model_validate(claim)

    async def update_status(
        self,
        claim_id: str,
        new_status: ClaimStatus,
    ) -> Optional[ClaimResponse]:
        claim = self._claims.get(claim_id)
        if not claim:
            return None

        claim["status"] = new_status
        claim["updatedAt"] = datetime.now(timezone.utc)

        return ClaimResponse.model_validate(claim)

    async def exists(self, claim_id: str) -> bool:
        return claim_id in self._claims


claims_repository = ClaimsRepository()