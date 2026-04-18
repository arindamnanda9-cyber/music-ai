from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base, SessionLocal
from app.models import Commit
from aiml.main_ai import process_audio

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    db = SessionLocal()

    try:
        audio_bytes = await file.read()

        result = process_audio(audio_bytes)

        if not result.get("captured"):
            return {"captured": False}

        commit = Commit(
            description=result["description"],
            bpm=result["bpm"],
            key=result["key"],
            mood=result["mood"]
        )

        db.add(commit)
        db.commit()

        return {"captured": True, "commit": result}

    except Exception as e:
        print("ERROR:", e)
        return {"captured": False}

    finally:
        db.close()