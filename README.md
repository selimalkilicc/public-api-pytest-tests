public-api-pytest-tests

AQA Home Test – Automated API Test Framework built with Python and Pytest.

This project contains automated API tests for a public API, focusing on:
- Test result validation
- Parametrized test design
- Clean and scalable test structure
- Clear documentation and written test cases

API Under Test
- Name: JSONPlaceholder
- Type: Public REST API (listed in public-apis repository)
- Base URL: https://jsonplaceholder.typicode.com

JSONPlaceholder is a stable public API suitable for demonstrating API testing strategies such as contract validation, filtering, and negative scenarios.

Tech Stack
- Python 3.9+
- Pytest
- Requests
- Pytest parametrization (@pytest.mark.parametrize)

Project Structure

public-api-pytest-tests/
├── src/
│   ├── config/
│   │   └── settings.py
│   ├── core/
│   │   ├── client.py
│   │   └── validators.py
│   └── tests/
│       ├── conftest.py
│       ├── test_posts.py
│       ├── test_comments.py
│       └── test_users.py
├── pytest.ini
├── requirements.txt
└── README.md


Setup & Run
1) Create virtual environment

python3 -m venv venv
source venv/bin/activate

2) Install dependencies

pip install -r requirements.txt

3) Run tests

pytest -q

Test Cases (Written in Table Form)

| ID    | Endpoint                | Method | Description                              | Validation 
| TC-01 | `/posts`                | GET    | Fetch all posts                          | Status `200`, response time threshold, JSON response, list length validation, required keys
| TC-02 | `/posts/{id}`           | GET    | Fetch post by id (parametrized)          | Status `200`, correct `id`, required fields                                                 
| TC-03 | `/posts/{id}`           | GET    | Invalid post id scenarios                | Status `404`                                                                                
| TC-04 | `/posts`                | POST   | Create a new post                        | Status `201`, payload validation, response contract                                         
| TC-05 | `/comments?postId={id}` | GET    | Filter comments by postId (parametrized) | Status `200`, all results match requested postId                                            
| TC-06 | `/users`                | GET    | Validate users contract                  | Status `200`, list size, nested object validation                                           



Validation Strategy (What and Why)
1. HTTP Status Code Validation

Ensures correct API behavior for both positive and negative scenarios (200, 201, 404).

2. Contract / Schema Validation

Checks the presence of required fields in responses to detect breaking API changes early.

3. Data Integrity Validation

Validates logical consistency of returned data (e.g., all comments belong to the requested postId).

4. Response Time Validation

A simple SLA check is applied to detect unusually slow responses from the API.

5. Parametrized Tests

pytest.mark.parametrize is used to reduce duplicated code while maintaining high test coverage.


Notes on Stability

A retry mechanism is applied for transient HTTP errors (e.g., 429, 5xx) to reduce flakiness.

The API is public and unauthenticated, making it suitable for demonstration purposes.


Known Warnings

On macOS, a warning related to urllib3 and LibreSSL may appear:

NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+

This is a known issue on macOS environments and does not affect test execution or results.


Conclusion

This project demonstrates a clean, maintainable API automation framework using Pytest, following best practices such as:
- Parametrized testing
- Clear validations
- Readable structure
- Explicit documentation