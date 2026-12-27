# Smart Job Tracker
A local full-stack application to organize applications, roles and progress. FastAPI serves a responsive HTML/JavaScript dashboard and a JSON REST API. SQLite persists jobs; SQL queries use bound parameters.

## Quick start
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
Open http://127.0.0.1:8000 and add sample applications. API documentation: /docs.
```bash
python -m unittest -v
```
Tests cover creation, listing, status updates, validation, missing IDs and the HTML response. The UI is a lightweight prototype, not a multi-user service. Do not expose it publicly without authentication, authorization, CSRF strategy and a security review. Use fictional data in screenshots; database files are ignored.
