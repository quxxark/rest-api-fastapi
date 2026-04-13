# Claims API Tests Documentation

## Class `TestCreateClaim` - Claim Creation Tests

### Positive Tests (`@pytest.mark.positive`)

#### `test_create_claim_minimal`
**Purpose:** Test creating a claim with minimal data  
**Verifies:**
- Response status: 201 CREATED
- Automatic status: "OPEN" (if not specified)
- Presence of ID in response
- Policy number matches input

#### `test_create_claim_with_status`
**Purpose:** Create claim with explicit status  
**Verifies:**
- Response status: 201 CREATED
- Specified status is set ("IN_REVIEW")

#### `test_create_claim_id_is_uuid`
**Purpose:** Validate claim ID format  
**Verifies:** ID follows UUID standard

#### `test_create_claim_created_equals_updated_at`
**Purpose:** Verify timestamps on creation  
**Verifies:** `createdAt` equals `updatedAt` upon creation

### Negative Tests (`@pytest.mark.negative`)

#### `test_create_claim_missing_required_field` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Missing required field (policyNumber)  
**Expected:** 400 BAD_REQUEST

#### `test_create_claim_empty_field` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Empty required field  
**Expected:** 400 BAD_REQUEST

#### `test_create_claim_invalid_date_format` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Invalid date format  
**Expected:** 400 BAD_REQUEST

#### `test_create_claim_invalid_status_value`
**Purpose:** Non-existent status value  
**Expected:** 422 UNPROCESSABLE_CONTENT

#### `test_create_claim_status_lowercase`
**Purpose:** Status in lowercase  
**Expected:** 422 UNPROCESSABLE_CONTENT

#### `test_create_claim_damage_date_in_future` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Damage date in the future  
**Expected:** 422 UNPROCESSABLE_CONTENT

#### `test_create_claim_null_policy_number` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Null value for required field  
**Expected:** 400 BAD_REQUEST

#### `test_create_claim_extra_field_ignored`
**Purpose:** Extra fields should be ignored  
**Verifies:**
- Response status: 201 CREATED
- Extra field not present in response

---

## Class `TestGetClaim` - Claim Retrieval Tests

### Positive Tests

#### `test_get_existing_claim`
**Purpose:** Retrieve existing claim  
**Verifies:**
- Response status: 200 OK
- All required fields present
- ID and policy number match

#### `test_get_claim_after_status_update`
**Purpose:** Retrieve claim after status update  
**Verifies:** Current status reflects update

### Negative Tests

#### `test_get_nonexistent_claim`
**Purpose:** Retrieve non-existent claim  
**Expected:** 404 NOT_FOUND

#### `test_get_claim_invalid_uuid_format` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Invalid UUID format  
**Expected:** 400 BAD_REQUEST

#### `test_get_claim_empty_id` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Empty ID parameter  
**Expected:** 400 BAD_REQUEST

---

## Class `TestUpdateClaimStatus` - Status Update Tests

### Positive Tests

#### `test_valid_status_transition`
**Purpose:** Valid status change  
**Verifies:**
- Response status: 200 OK
- New status is set
- `updatedAt` changed

#### `test_complete_workflow`
**Purpose:** Complete status workflow  
**Verifies:** Sequential transitions: IN_REVIEW → APPROVED → PAID

#### `test_update_changes_only_status_and_updated_at`
**Purpose:** Update operation isolation  
**Verifies:**
- Only status and `updatedAt` change
- Other fields (`policyNumber`, `createdAt`) unchanged

### Negative Tests

#### `test_update_status_same_value`
**Purpose:** Update to current status  
**Expected:** 200 OK (idempotency)

#### `test_update_status_invalid_value`
**Purpose:** Invalid status value  
**Expected:** 422 UNPROCESSABLE_CONTENT

#### `test_update_status_null` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Null status value  
**Expected:** 400 BAD_REQUEST

#### `test_invalid_status_transition`
**Purpose:** Invalid status transition  
**Expected:** 409 CONFLICT

#### `test_update_nonexistent_claim`
**Purpose:** Update non-existent claim  
**Expected:** 404 NOT_FOUND

---

## Class `TestListClaims` - Claims Listing Tests

### Positive Tests

#### `test_list_all_claims`
**Purpose:** List all claims  
**Verifies:**
- Response status: 200 OK
- Response is a list
- Minimum item count

#### `test_filter_by_status`
**Purpose:** Filter by status  
**Verifies:** All returned claims have specified status

#### `test_list_empty_result`
**Purpose:** Empty result set  
**Verifies:**
- Response status: 200 OK (not an error!)
- Empty list response

#### `test_list_contains_created_claim`
**Purpose:** Data consistency  
**Verifies:** Created claim appears in general list

### Negative Tests

#### `test_filter_invalid_status`
**Purpose:** Filter by invalid status  
**Expected:** 422 UNPROCESSABLE_CONTENT

#### `test_pagination` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Pagination testing  
**Verifies:**
- Pages don't overlap
- Skip/limit parameters work correctly

#### `test_list_invalid_limit` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Negative limit parameter  
**Expected:** 400 BAD_REQUEST

#### `test_list_invalid_skip` SKIPPED
**Skip Reason:** API defect (JIRA-DEFECT-KEY)  
**Purpose:** Negative skip parameter  
**Expected:** 400 BAD_REQUEST

---

## Test Statistics

**Total Tests:** 36  
**Active:** 25 (69.4%)  
**Skipped:** 11 (30.6%) - require API fixes  
**Categories:**
- Smoke tests: 5
- Regression tests: 36
- Positive tests: 15
- Negative tests: 21

## Known API Issues (Defects)

1. **Required field validation** - missing fields not handled
2. **Format validation** - dates, empty strings
3. **Pagination** - not implemented/not working
4. **Edge case handling** - null values, boundary cases

**Recommendation:** Enable skipped tests after fixing corresponding API defects.