# ClinicCare Mini EMR

A minimal, secure, and intuitive Electronic Medical Records (EMR) system for managing patient consultation notes and ICD-10 diagnosis codes.

## Features

- 🔍 Search ICD-10 diagnostic codes
- 📝 Record patient consultation notes with diagnosis codes
- 📋 List and view past consultation notes
- 🔐 JWT authentication for doctors
- ✅ Input validation and error handling

## Tech Stack

**Backend:**
- FastAPI (Python web framework)
- SQLite (Database)
- Pydantic (Data validation)
- JWT (Authentication)

**Frontend:**
- Vue 3 (JavaScript framework)
- Vite (Build tool)
- Axios (HTTP client)

## Project Structure

```
ClinicCare Mini EMR/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   └── routers/
│   │       ├── __init__.py
│   │       ├── diagnosis.py
│   │       └── consultation.py
│   ├── init_db.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── views/
│   │   ├── services/
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file (copy from `.env.example` and update values):
```bash
cp .env.example .env
```

6. Initialize the database with ICD-10 codes:
```bash
python init_db.py
```

7. Run the backend server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

### Default Login Credentials

- Username: `doctor@clinic.com`
- Password: `password123`

## API Endpoints

### Authentication
- `POST /auth/login` - Login and get JWT token
- `POST /auth/register` - Register new doctor

### Diagnosis
- `GET /diagnosis?search=<term>` - Search diagnosis codes

### Consultation
- `POST /consultation` - Save a consultation note
- `GET /consultation` - List all consultation notes

## Development

This project follows best practices for:
- RESTful API design
- Input validation with Pydantic
- Error handling
- Authentication and authorization
- Clean code structure

## License

MIT License
