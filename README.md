# Claims API

A minimal REST API for managing insurance claims built with FastAPI.

## Features

- Create claims with auto-generated UUIDs
- Retrieve claims by ID
- Update claim status following workflow (OPEN → IN_REVIEW → APPROVED → PAID)
- List claims with optional status filtering
- Validation with custom error handling

## Quick Start

- OS Ubuntu / MacOS
- Python 3.12+
- pip3

## Local Development Workflow

- Create Virtual Environment: `python3 -m venv venv`  
- Activate Virtual Environment: `source venv/bin/activate`  
- Install API Dependencies: `pip3 install -r requirements.txt`  
- Install Test Dependencies: `pip3 install -r tests/tests-requirements.txt`  
- Start the API Server: `python3 main.py` (The API will be available at http://localhost:8000)  
- Run Tests: `pytest` (All test cases will be executed)  
- Multiprocess Test running: `pytest -n8` (-nX, where X is amount of processes)  
- Stop the API Server: `ctrl+C`  
- Deactivate Virtual Environment: `deactivate`  
- Test results will be stored: `./tests/reports/report.html`  

Pytest options:

    pytest  -  Run all tests
    pytest -m smoke  -  Run with marks
    pytest tests/api/test_claims_api.py::TestCreateClaim  -  Run one class
    pytest tests/api/test_claims_api.py::TestCreateClaim::test_create_claim_minimal  -  Run one test

## API endpoints

| Method |   Endpoint   |           Description            |
|:------:|:------------:|:---------------------------------|
| GET    | /claims/     | List claims (filter by ?status=) |
| GET    | /claims/{id} | Get claim by ID                  |
| POST   | /claims/     | Create a new claim               |
| PATCH  | /claims/{id} | Update claim status              |
| GET    | /health/     | Check API health status          |

## Create claim request

```json
{
  "policyNumber": "string",
  "claimantName": "string",
  "damageDate": "date (YYYY-MM-DD)",
  "lossDescription": "string",
  "status": "string (optional, defaults to OPEN)"
}
```

## Claim Response

```json
{
  "id": "uuid",
  "policyNumber": "string",
  "claimantName": "string",
  "damageDate": "date",
  "lossDescription": "string",
  "status": "string",
  "createdAt": "datetime",
  "updatedAt": "datetime"
}
```

## Project structure

EMIL/  
├── main.py                    # Application entry point  
├── requirements.txt           # Production API dependencies  
├── tests/  
│   ├── tests-requirements.txt # Test dependencies  
|   ├── conftest.py            # Test fixtures  
|   ├── scripts/               # Test scripts  
|   ├── reports/               # Test results  
|   ├── integration            # Integration tests  
|   └── api                    # API tests  
├── docs/                      # API and tests specification  
├── api/                       # API endpoints  
├── core/                      # Configuration  
├── models/                    # Data models  
├── services/                  # Business logic  
└── repositories/              # Data access  

## GitHub Actions Workflow

The project includes automated testing via GitHub Actions
Trigger: On pull requests to main or develop branches

## Branch Protection Rules

- Status checks must pass before merging
- Branches must be up to date
- Required: Regression tests passing

## Example Requests

Create a Claim

```bash
curl -X POST "http://localhost:8000/claims/" \
  -H "Content-Type: application/json" \
  -d '{
    "policyNumber": "POL123456",
    "claimantName": "John Smith",
    "damageDate": "2024-01-15",
    "lossDescription": "Car accident on highway"
  }'
```

Update Claim Status

```bash
curl -X PATCH "http://localhost:8000/claims/{id}" \
  -H "Content-Type: application/json" \
  -d '{"status": "IN_REVIEW"}'
```

List Claims by Status

```bash
curl "http://localhost:8000/claims/?status=OPEN"
```

Health Check

```bash
curl "http://localhost:8000/health/"
```

## License

This project is for educational/demonstration purposes. 
Production usage would require additional features like database persistence, 
authentication, and more comprehensive error handling.