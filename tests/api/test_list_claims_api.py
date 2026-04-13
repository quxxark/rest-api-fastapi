import pytest
from http import HTTPStatus


@pytest.mark.regression
class TestListClaims:
    """ Tests for claims listing """
    
    @pytest.mark.smoke
    def test_list_all_claims(self, claims_client, sample_claim_data):
        for i in range(3):
            data = sample_claim_data.copy()
            data["policyNumber"] = f"POL-LIST-{i}"
            claims_client.create_claim(data)
        
        response = claims_client.list_claims()
        
        assert response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK}, got {response.status_code}"
        assert isinstance(response.json(), list), "Response should be a list"
        assert len(response.json()) >= 3, f"Expected at least 3 claims, got {len(response.json())}"
    
    @pytest.mark.smoke
    def test_filter_by_status(self, claims_client, sample_claim_data):
        statuses = ["OPEN", "IN_REVIEW", "APPROVED"]
        for status in statuses:
            data = sample_claim_data.copy()
            data["status"] = status
            data["policyNumber"] = f"POL-{status}"
            claims_client.create_claim(data)
        
        response = claims_client.list_claims(status="OPEN")
        
        assert response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK}, got {response.status_code}"
        claims = response.json()
        
        if claims:
            for claim in claims:
                assert claim["status"] == "OPEN", f"Expected status 'OPEN', got '{claim['status']}'"
    
    def test_list_empty_result(self, claims_client):
        # TODO: Should be implemented removing all previously created claims
        # Now it's impossible because the API does not suupport DELETE method by requirements
        response = claims_client.list_claims()

        assert response.status_code == HTTPStatus.OK, f"Expected {HTTPStatus.OK} for empty list, got {response.status_code}"
        assert isinstance(response.json(), list), f"Expected list response, got {type(response.json())}"

    def test_list_contains_created_claim(self, claims_client, sample_claim_data):
        create_response = claims_client.create_claim(sample_claim_data)
        claim_id = create_response.json()["id"]

        response = claims_client.list_claims()

        assert any(c["id"] == claim_id for c in response.json()), f"Created claim id {claim_id} not found in list response"

    @pytest.mark.negative
    def test_filter_invalid_status(self, claims_client):
        response = claims_client.list_claims(status="INVALID_STATUS")
        
        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, f"Expected status code {HTTPStatus.UNPROCESSABLE_ENTITY}, got {response.status_code}"
    
    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    def test_pagination(self, claims_client, sample_claim_data):
        for i in range(15):
            data = sample_claim_data.copy()
            data["policyNumber"] = f"POL-PAGE-{i}"
            claims_client.create_claim(data)
        
        page1 = claims_client.list_claims(skip=0, limit=5)
        assert page1.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK} for page1, got {page1.status_code}"
        
        page2 = claims_client.list_claims(skip=5, limit=5)
        assert page2.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK} for page2, got {page2.status_code}"
        
        if page1.json() and page2.json():
            page1_ids = {claim["id"] for claim in page1.json()}
            page2_ids = {claim["id"] for claim in page2.json()}
            assert page1_ids.isdisjoint(page2_ids), f"Pages contains overlapping records: {len(page1_ids & page2_ids)}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_list_invalid_limit(self, claims_client):
        response = claims_client.list_claims(limit=-1)

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected {HTTPStatus.BAD_REQUEST} for negative limit, got {response.status_code}"

    @pytest.mark.skip(reason="Skip due to API defect: JIRA-DEFECT-KEY")
    @pytest.mark.negative
    def test_list_invalid_skip(self, claims_client):
        response = claims_client.list_claims(skip=-10)

        assert response.status_code == HTTPStatus.BAD_REQUEST, f"Expected {HTTPStatus.BAD_REQUEST} for negative skip, got {response.status_code}"