import pytest
import uuid
from http import HTTPStatus


@pytest.mark.regression
class TestUpdateClaimStatus:
    """ Tests for Claim status update """
    
    def test_valid_status_transition(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]
        
        update_response = claims_client.update_status(claim_id, "IN_REVIEW")
        
        assert update_response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK}, got {update_response.status_code}"
        assert update_response.json()["status"] == "IN_REVIEW", f"Expected status 'IN_REVIEW', got '{update_response.json()['status']}'"
        assert update_response.json()["updatedAt"] != create_response.json()["updatedAt"], "updatedAt should be changed after status update"
    
    @pytest.mark.smoke
    def test_complete_workflow(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]
        
        for new_status in ["IN_REVIEW", "APPROVED", "PAID"]:
            response = claims_client.update_status(claim_id, new_status)
            assert response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK} for status '{new_status}', got {response.status_code}"
            assert response.json()["status"] == new_status, f"Expected status '{new_status}', got '{response.json()['status']}'"
    
    def test_update_changes_only_status_and_updated_at(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        original = create_response.json()
        claim_id = original["id"]

        update_response = claims_client.update_status(claim_id, "IN_REVIEW")
        updated = update_response.json()

        assert updated["status"] == "IN_REVIEW", f"Expected status IN_REVIEW, got {updated['status']}"
        assert updated["policyNumber"] == original["policyNumber"], "policyNumber should not change after status update"
        assert updated["createdAt"] == original["createdAt"], "createdAt should not change after status update"
        assert updated["updatedAt"] != original["updatedAt"], "updatedAt should change after status update"

    @pytest.mark.negative
    def test_update_status_same_value(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]

        response = claims_client.update_status(claim_id, "OPEN")

        assert response.status_code == HTTPStatus.OK, f"Expected {HTTPStatus.OK} when updating to same status, got {response.status_code}"

    @pytest.mark.negative
    def test_update_status_invalid_value(self, claims_client, sample_claim_data):
        claim_id = claims_client.create_claim(sample_claim_data).json()["id"]

        response = claims_client.update_status(claim_id, "WRONG")

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, f"Expected status {HTTPStatus.UNPROCESSABLE_ENTITY} for invalid status, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_update_status_null(self, claims_client, sample_claim_data):
        claim_id = claims_client.create_claim(sample_claim_data).json()["id"]

        response = claims_client.update_status(claim_id, None)

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected status {HTTPStatus.BAD_REQUEST} for null status, got {response.status_code}"


    @pytest.mark.negative
    def test_invalid_status_transition(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["status"] = "IN_REVIEW"
        create_response = claims_client.create_claim(data)
        claim_id = create_response.json()["id"]
        
        update_response = claims_client.update_status(claim_id, "OPEN")
        
        assert update_response.status_code == HTTPStatus.CONFLICT, f"Expected status code {HTTPStatus.CONFLICT}, got {update_response.status_code}"
    
    @pytest.mark.negative
    def test_update_nonexistent_claim(self, claims_client):
        non_existent_id = str(uuid.uuid4())
        response = claims_client.update_status(non_existent_id, "IN_REVIEW")
        
        assert response.status_code == HTTPStatus.NOT_FOUND, f"Expected status code {HTTPStatus.NOT_FOUND}, got {response.status_code}"
