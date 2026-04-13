import pytest
import requests
from typing import Dict, Any, Generator
import os
from dotenv import load_dotenv


load_dotenv()

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API_VERSION = os.getenv("API_VERSION", "")

@pytest.fixture(scope="session")
def base_url() -> str:
    return f"{BASE_URL}{API_VERSION}"

@pytest.fixture(scope="session")
def api_client(base_url: str) -> requests.Session:
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "Claims-API-Tests/1.0"
    })
    
    session.request = lambda method, url, **kwargs: requests.Session.request(
        session, method, url, timeout=(5, 30), **kwargs
    )
    
    return session

@pytest.fixture
def claims_client(api_client: requests.Session, base_url: str):
    class ClaimsClient:
        def __init__(self):
            self.client = api_client
            self.base_url = f"{base_url}/claims"
        
        def create_claim(self, data: Dict[str, Any]):
            return self.client.post(f"{self.base_url}/", json=data)
        
        def get_claim(self, claim_id: str):
            return self.client.get(f"{self.base_url}/{claim_id}")
        
        def update_status(self, claim_id: str, status: str):
            return self.client.patch(f"{self.base_url}/{claim_id}", json={"status": status})
        
        def list_claims(self, status: str = None, skip: int = 0, limit: int = 100):
            params = {}
            if status:
                params["status"] = status
            if skip:
                params["skip"] = skip
            if limit:
                params["limit"] = limit
            
            return self.client.get(f"{self.base_url}/", params=params)
        
        def delete_claim(self, claim_id: str):
            return self.client.delete(f"{self.base_url}/{claim_id}")
    
    return ClaimsClient()

@pytest.fixture
def health_client(api_client: requests.Session, base_url: str):
    def get_health():
        return api_client.get(f"{base_url}/health/")
    
    return get_health

@pytest.fixture
def clean_claims(claims_client) -> Generator:
    # TODO: claims cleaner before testing
    yield
    # TODO: claims cleaner after testing

@pytest.fixture
def sample_claim_data() -> Dict[str, Any]:
    return {
        "policyNumber": "POL-TEST-001",
        "claimantName": "Test User",
        "damageDate": "2024-01-15",
        "lossDescription": "Test damage description"
    }