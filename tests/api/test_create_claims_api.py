import pytest
import uuid
from http import HTTPStatus
from datetime import datetime, timedelta, timezone


@pytest.mark.regression
@pytest.mark.positive
class TestCreateClaim:
    """ Tests for claim creation """
    
    @pytest.mark.smoke
    def test_create_claim_minimal(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data.pop("status", None)
        
        response = claims_client.create_claim(data)
        
        assert response.status_code == HTTPStatus.CREATED, f"Expected status code {HTTPStatus.CREATED}, got {response.status_code}"
        assert response.json()["status"] == "OPEN", f"Expected status 'OPEN', got '{response.json()['status']}'"
        assert "id" in response.json(), "Response should contain 'id' field"
        assert response.json()["policyNumber"] == data["policyNumber"], f"Expected policy number '{data['policyNumber']}', got '{response.json()['policyNumber']}'"
    
    def test_create_claim_with_status(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["status"] = "IN_REVIEW"
        
        response = claims_client.create_claim(data)
        
        assert response.status_code == HTTPStatus.CREATED, f"Expected status code {HTTPStatus.CREATED}, got {response.status_code}"
        assert response.json()["status"] == "IN_REVIEW", f"Expected status 'IN_REVIEW', got '{response.json()['status']}'"

    def test_create_claim_id_is_uuid(self, claims_client, sample_claim_data):
        response = claims_client.create_claim(sample_claim_data)
        claim_id = response.json()["id"]

        try:
            uuid.UUID(claim_id)
        except ValueError:
            pytest.fail(f"Returned id '{claim_id}' is not a valid UUID")

    def test_create_claim_created_equals_updated_at(self, claims_client, sample_claim_data):
        response = claims_client.create_claim(sample_claim_data)
        body = response.json()

        assert body["createdAt"] == body["updatedAt"], (
            f"Expected createdAt == updatedAt on creation, "
            f"got createdAt={body['createdAt']} updatedAt={body['updatedAt']}"
        )

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_create_claim_missing_required_field(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data.pop("policyNumber")
        
        response = claims_client.create_claim(data)
        
        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected status code {HTTPStatus.BAD_REQUEST}, got {response.status_code}"
        assert "error" in response.json() or "errors" in response.json(), "Response should contain error information"
    
    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_create_claim_empty_field(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["policyNumber"] = ""
        
        response = claims_client.create_claim(data)
        
        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected status code {HTTPStatus.BAD_REQUEST}, got {response.status_code}"
    
    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_create_claim_invalid_date_format(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["damageDate"] = "2024/01/15"
        
        response = claims_client.create_claim(data)

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected status code {HTTPStatus.BAD_REQUEST}, got {response.status_code}"

    @pytest.mark.negative
    def test_create_claim_invalid_status_value(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["status"] = "UNKNOWN_STATUS"

        response = claims_client.create_claim(data)
        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, f"Expected status code {HTTPStatus.UNPROCESSABLE_ENTITY}, got {response.status_code}"

    @pytest.mark.negative
    def test_create_claim_status_lowercase(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["status"] = "open"

        response = claims_client.create_claim(data)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, f"Expected status code {HTTPStatus.UNPROCESSABLE_ENTITY}, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_create_claim_damage_date_in_future(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        tomorrow = datetime.now(timezone.utc) + timedelta(days=1)
        data["damageDate"] = tomorrow.strftime("%Y-%m-%d")

        response = claims_client.create_claim(data)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, f"Expected status code {HTTPStatus.UNPROCESSABLE_ENTITY}, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_create_claim_null_policy_number(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["policyNumber"] = None

        response = claims_client.create_claim(data)

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected {HTTPStatus.BAD_REQUEST} for null policyNumber, got {response.status_code}"

    @pytest.mark.negative
    def test_create_claim_extra_field_ignored(self, claims_client, sample_claim_data):
        data = sample_claim_data.copy()
        data["unexpectedField"] = "SHOULD_NOT_BE_SAVED"

        response = claims_client.create_claim(data)

        assert response.status_code == HTTPStatus.CREATED, f"Expected {HTTPStatus.CREATED} with extra field ignored, got {response.status_code}"
        assert "unexpectedField" not in response.json(), "Unexpected field should not be present in response"
