import pytest
from http import HTTPStatus


@pytest.mark.regression
@pytest.mark.integration
@pytest.mark.slow
class TestClaimWorkflow:
    
    def test_full_claim_lifecycle(self, claims_client):
        # 1. Claim creation
        create_data = {
            "policyNumber": "POL-WF-001",
            "claimantName": "Workflow User",
            "damageDate": "2024-01-15",
            "lossDescription": "Integration test damage"
        }
        
        create_response = claims_client.create_claim(create_data)
        assert create_response.status_code == HTTPStatus.CREATED
        claim_id = create_response.json()["id"]
        
        # 2. Get claim
        get_response = claims_client.get_claim(claim_id)
        assert get_response.status_code == HTTPStatus.OK
        assert get_response.json()["status"] == "OPEN"
        
        # 3. Status update
        for new_status in ["IN_REVIEW", "APPROVED", "PAID"]:
            update_response = claims_client.update_status(claim_id, new_status)
            assert update_response.status_code == HTTPStatus.OK
            assert update_response.json()["status"] == new_status
        
        # 4. Filtering
        list_response = claims_client.list_claims(status="PAID")
        assert list_response.status_code == HTTPStatus.OK
        paid_claims = [c for c in list_response.json() if c["id"] == claim_id]
        assert len(paid_claims) == 1
        
        # TODO: 5. Delete claim
        # delete_response = claims_client.delete_claim(claim_id)
        # assert delete_response.status_code == HTTPStatus.NO_CONTENT
        
        # TODO: 6. Check that claim was deleted
        # get_after_delete = claims_client.get_claim(claim_id)
        # assert get_after_delete.status_code == HTTPStatus.NOT_FOUND
    
    def test_concurrent_status_updates(self, claims_client, sample_claim_data):
        # Create claim
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]
        
        # Multiple updates 
        responses = []
        for status in ["IN_REVIEW", "APPROVED", "PAID"]:
            response = claims_client.update_status(claim_id, status)
            responses.append(response)
        
        # Check that the latest status is PAID
        assert responses[-1].json()["status"] == "PAID"