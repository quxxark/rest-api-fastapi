import pytest
import uuid
from http import HTTPStatus


@pytest.mark.regression
class TestGetClaim:
    """ Tests for getting claims """

    @pytest.mark.smoke
    def test_get_existing_claim(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]
        
        get_response = claims_client.get_claim(claim_id)
        
        assert get_response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK}, got {get_response.status_code}"

        required_fields = ["id", "policyNumber", "claimantName", "damageDate", "lossDescription", "status", "createdAt", "updatedAt"]
    
        for field in required_fields:
            assert field in get_response.json(), f"Missing required field: {field} :: {get_response.json()}"

        assert get_response.json()["id"] == claim_id, f"Expected claim id '{claim_id}', got '{get_response.json()['id']}'"
        assert get_response.json()["policyNumber"] == sample_claim_data["policyNumber"], f"Expected policy number '{sample_claim_data['policyNumber']}', got '{get_response.json()['policyNumber']}'"
    
    def test_get_claim_after_status_update(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]

        claims_client.update_status(claim_id, "IN_REVIEW")
        get_response = claims_client.get_claim(claim_id)

        assert get_response.json()["status"] == "IN_REVIEW", f"Expected status IN_REVIEW after update, got {get_response.json()['status']}"

    @pytest.mark.negative
    def test_get_nonexistent_claim(self, claims_client):
        non_existent_id = str(uuid.uuid4())
        response = claims_client.get_claim(non_existent_id)
        
        assert response.status_code == HTTPStatus.NOT_FOUND, f"Expected status code {HTTPStatus.NOT_FOUND}, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_get_claim_invalid_uuid_format(self, claims_client):
        response = claims_client.get_claim("not-a-uuid")

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected {HTTPStatus.BAD_REQUEST} for invalid UUID format, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_get_claim_empty_id(self, claims_client):
        response = claims_client.get_claim("")

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected {HTTPStatus.BAD_REQUEST} for empty id, got {response.status_code}"
