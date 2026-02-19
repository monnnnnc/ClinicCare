# ClinicCare Mini EMR - Setup Guide

## Quick Start

Follow these steps to get the application running:


### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Unix/MacOS:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
# Or on Unix/MacOS:
# cp .env.example .env

# Initialize database with ICD-10 codes and default doctor
python init_db.py

# Run the backend server
uvicorn app.main:app --reload
```

The API will be running at: http://localhost:8000
API Documentation: http://localhost:8000/docs

### 2. Frontend Setup (in a new terminal)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will be running at: http://localhost:5173

## Default Login Credentials

- **Email:** doctor@clinic.com
- **Password:** password123

## Project Features

✅ **Backend (FastAPI)**
- JWT authentication with login/register endpoints
- Search ICD-10 diagnosis codes (100 codes included)
- Create consultation notes with diagnosis codes
- List all consultation records
- Input validation with Pydantic
- Error handling
- SQLite database
- Auto-generated API documentation

✅ **Frontend (Vue 3)**
- Login page with authentication
- Consultations list page with table view
- New consultation form with diagnosis code search
- Responsive design
- Real-time diagnosis code search
- Multi-select diagnosis codes
- Form validation

## API Endpoints

### Authentication
- `POST /auth/register` - Register new doctor
- `POST /auth/login` - Login (returns JWT token)
- `GET /auth/me` - Get current doctor info

### Diagnosis
- `GET /diagnosis?search=<term>` - Search diagnosis codes

### Consultation
- `POST /consultation` - Create consultation note
- `GET /consultation` - List all consultations
- `GET /consultation?patient_id=<id>` - Filter by patient

## Testing the Application

1. Open http://localhost:5173 in your browser
2. Login with default credentials
3. Create a new consultation:
   - Enter patient details
   - Search for diagnosis codes (try "diabetes", "E11", "hypertension", etc.)
   - Select one or more diagnosis codes
   - Enter consultation notes
   - Save
4. View all consultations in the list

## Development Notes

- Backend uses SQLite database (cliniccare.db)
- Frontend uses Axios for API calls
- JWT tokens stored in localStorage
- CORS enabled for local development
- All 100 ICD-10 codes are searchable by code or description

## Troubleshooting

**Backend won't start:**
- Make sure virtual environment is activated
- Check if port 8000 is available
- Verify all dependencies are installed

**Frontend won't start:**
- Make sure Node.js is installed (v16+)
- Delete node_modules and run `npm install` again
- Check if port 5173 is available

**Can't login:**
- Make sure backend is running
- Check browser console for errors
- Verify database was initialized with `python init_db.py`

## Next Steps

Optional enhancements you could add:
- Edit/delete consultations
- Patient management module
- Search and filter consultations
- Export consultations to PDF
- Multi-doctor support with role-based access
- Audit logs
- Unit tests
