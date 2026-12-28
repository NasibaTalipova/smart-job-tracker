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

## Interactive browser demo

**[Open live demo](https://nasibatalipova.github.io/smart-job-tracker/)**

Open the standalone `index.html` directly in a web browser, or run `python -m http.server 8000` in the repository and visit http://localhost:8000. No package installation is needed for this browser demo. It is separate from the Python implementation and uses fictional inputs.

Add, filter, update and remove fictional applications. Browser local storage is independent of the SQLite API.

Run the browser-logic checks with Node.js 18+:

```bash
node standalone.test.cjs
```
