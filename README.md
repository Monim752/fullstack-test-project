# ai-social-scheduler

⚙️Backend Setup (FastAPI)

Go to backend folder:

cd backend


Create a virtual environment:

python -m venv .venv
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Run FastAPI server:

uvicorn app.main:app --reload --port 8000


Test:

Health check → http://127.0.0.1:8000/health

API docs (Swagger) → http://127.0.0.1:8000/docs

🖥️ Frontend Setup (Next.js + React)

Open a new terminal and go to frontend:

cd frontend


Install Node.js dependencies:

npm install


Start frontend dev server:

npm run dev


Open in browser:
http://localhost:3000
