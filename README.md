# My Diary

A simple diary MVP with a sepia-themed frontend, a Django backend, PostgreSQL storage via Docker, and Gemini-powered diary chat grounded only in your diary entries.

## What it does

- Save daily diary entries
- Store them in PostgreSQL through Docker
- Ask Gemini questions about your diary using a diary-only RAG prompt
- Seed sample diary entries for demo purposes

## Local setup

1. Start Docker services
   - docker compose up -d

2. Use the project virtual environment
   - .\.venv\Scripts\activate

3. Install backend dependencies
   - cd backend
   - pip install -r requirements.txt

4. Apply database migrations
   - python manage.py migrate

5. Seed sample diary entries
   - python manage.py seed_diaries

New: run migrations and seed in one command
- To run migrations and then seed the database in one step, use:

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py migrate_and_seed
```
This runs `migrate` then `seed_diaries` automatically.

7. Re-upsert embeddings into Chroma
   - If you add or modify diary entries and want to rebuild or refresh vectors in Chroma, run:

```bash
cd backend
python manage.py reupsert_vectors
# or preview without contacting the embedding service:
python manage.py reupsert_vectors --dry-run
```

6. Start the backend
   - Run Django on a different port than Chroma (Chroma uses port 8000). Recommended:

```powershell
cd backend
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

Note: Do not run Django on port 8000 — that port is reserved for the Chroma REST server used for embeddings.

7. Start the frontend
   - cd frontend
   - npm install
   - npm run dev

## Gemini configuration

Put your API key and preferred model in backend/.env:

```env
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.6-flash
```
