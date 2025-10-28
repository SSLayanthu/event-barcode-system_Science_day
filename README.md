# Event Barcode System (FastAPI + React) - Updated with Admin Auth
This updated scaffold includes JWT-based admin authentication and a minimal Admin UI.

## What's new
- Admin model & user creation script
- Auth endpoints: /auth/signup, /auth/login (OAuth2 password flow)
- Protected admin endpoints: /admin/create-session, /admin/list-sessions, /admin/list-applicants
- Frontend Login page and Admin dashboard (minimal)

## How to run locally
### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # windows: .\.venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=sqlite:///./test.db
export BASE_URL=http://localhost:3000
export SECRET_KEY=super-secret-change-this
uvicorn app.main:app --reload --port 8000
```
Initialize DB and create admin:
```bash
python -c "from app.database import init_db; init_db()"
INITIAL_ADMIN_USERNAME=admin INITIAL_ADMIN_PASSWORD=adminpass python app/scripts/create_first_admin.py
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## Deploying to Render
- Backend: create Web Service, set build/start commands, add env vars (DATABASE_URL, SECRET_KEY, SENDGRID_API_KEY, EMAIL_FROM, BASE_URL)
- Run the create_first_admin.py script once in Render shell to create the initial admin user.

