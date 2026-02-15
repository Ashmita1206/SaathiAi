# Quick Start Guide

This guide will help you get the AI Community Access Assistant running locally in minutes.

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.11 or higher (`python --version`)
- ✅ Node.js 18 or higher (`node --version`)
- ✅ Docker and Docker Compose (`docker --version`)

## Step 1: Start Database Services (1 minute)

```bash
# Start PostgreSQL and Redis
docker-compose up -d

# Verify services are running
docker-compose ps
```

You should see both `postgres` and `redis` services running.

## Step 2: Setup Backend (2-3 minutes)

```bash
cd backend

# Run automated setup (creates venv and installs dependencies)
python setup.py

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Start the backend server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: http://localhost:8000

## Step 3: Setup Frontend (2-3 minutes)

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: http://localhost:3000

## Step 4: Verify Installation

1. **Backend API**: Visit http://localhost:8000/docs
   - You should see the Swagger UI with API documentation

2. **Frontend**: Visit http://localhost:3000
   - You should see the home screen with language toggle and microphone button

3. **Health Check**: Visit http://localhost:8000/api/v1/health
   - Should return `{"status": "healthy"}`

## Running Tests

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

## Troubleshooting

### Port Already in Use
If you get port conflicts:
- Backend (8000): Change port in uvicorn command
- Frontend (3000): Change port in `vite.config.ts`
- PostgreSQL (5432): Change port in `docker-compose.yml`
- Redis (6379): Change port in `docker-compose.yml`

### Database Connection Issues
```bash
# Check if PostgreSQL is running
docker-compose ps

# View PostgreSQL logs
docker-compose logs postgres

# Restart services
docker-compose restart
```

### Python Dependencies Issues
```bash
cd backend
# Recreate virtual environment
rm -rf venv
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Node Dependencies Issues
```bash
cd frontend
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Next Steps

1. **Add API Keys**: Edit `backend/.env` and add your:
   - OpenAI API key (for AI processing)
   - Google Cloud credentials (for STT/TTS)

2. **Explore the Code**: 
   - Backend: `backend/app/`
   - Frontend: `frontend/src/`

3. **Read the Spec**: Check `.kiro/specs/ai-community-access-assistant/`

4. **Start Development**: Follow the tasks in `tasks.md`

## Stopping Services

```bash
# Stop backend: Ctrl+C in backend terminal
# Stop frontend: Ctrl+C in frontend terminal

# Stop Docker services
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v
```

## Development Workflow

1. Make changes to code
2. Backend auto-reloads (FastAPI with --reload)
3. Frontend auto-reloads (Vite HMR)
4. Run tests: `pytest` (backend) or `npm test` (frontend)
5. Check API docs: http://localhost:8000/docs

## Need Help?

- Check README.md for detailed documentation
- Review the design document in `.kiro/specs/`
- Check logs: `docker-compose logs` for services
