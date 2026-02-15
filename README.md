# AI Community Access Assistant

Voice-first bilingual digital platform designed to bridge the information gap for underserved communities in India.

## Features

- 🎤 Voice-first interaction in Hindi and English
- 🗣️ Speech-to-text and text-to-speech capabilities
- 📋 Government scheme information access
- 📚 Educational resource discovery
- 💼 Job opportunity information
- 📱 Progressive Web App (PWA) with offline support
- 🌐 Low-bandwidth optimization

## Project Structure

```
.
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── core/        # Core configuration
│   │   ├── models/      # Database models
│   │   ├── services/    # Business logic
│   │   └── utils/       # Utilities
│   └── tests/           # Backend tests
├── frontend/            # React TypeScript frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   └── contexts/    # React contexts
│   └── public/          # Static assets
└── docker-compose.yml   # Local development services
```

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker and Docker Compose

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-community-access-assistant
```

### 2. Start local services (PostgreSQL and Redis)

```bash
docker-compose up -d
```

### 3. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env and add your API keys

# Run the backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at http://localhost:8000

### 4. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at http://localhost:3000

## Environment Variables

### Backend (.env)

```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/community_ai
REDIS_URL=redis://localhost:6379/0
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_CLOUD_CREDENTIALS=path/to/credentials.json
```

## API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

### Backend Tests

```bash
cd backend
pytest
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Development

- Backend runs on port 8000
- Frontend runs on port 3000
- PostgreSQL runs on port 5432
- Redis runs on port 6379

## License

MIT
