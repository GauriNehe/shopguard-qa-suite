# Manual QA Test Cases & Defect Report

## Test Cases Executed
| ID | Module | Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | Auth | Login with invalid credentials | Error banner shows | Pass |
| TC-02 | Search | Search valid keyword ('Jeans') | Relevant products render | Pass |
| TC-03 | Products API | GET /api/productsList | Status 200 + JSON product list | Pass |
| TC-04 | Search API | POST /api/searchProduct without payload | JSON responseCode 400 | Pass |

## Logged Defect
* **Bug ID:** BUG-01
* **Summary:** POST /api/searchProduct returns HTTP 200 OK transport status even when payload is missing (responseCode: 400 in body).
