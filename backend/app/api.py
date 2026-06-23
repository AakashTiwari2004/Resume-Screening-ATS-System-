from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
import shutil
import os
import uuid
from .services.extract import extract_text_from_file
from .services.embeddings import EmbeddingModel
from .vector_store import VectorStore
from .services.scoring import rank_results

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
RESUME_DIR = os.path.join(DATA_DIR, "resumes")
JOB_DIR = os.path.join(DATA_DIR, "jobs")

os.makedirs(RESUME_DIR, exist_ok=True)
os.makedirs(JOB_DIR, exist_ok=True)

router = APIRouter(prefix="/api")

# Initialize components (simple singletons)
embedding_model = EmbeddingModel()
vector_store = VectorStore(persist_directory=os.path.join(DATA_DIR, "chroma"))

@router.post('/upload-resume')
async def upload_resume(file: UploadFile = File(...)):
    # Save file
    uid = str(uuid.uuid4())
    filename = f"{uid}_{file.filename}"
    dest = os.path.join(RESUME_DIR, filename)
    with open(dest, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    text = extract_text_from_file(dest)
    if not text:
        raise HTTPException(status_code=400, detail="Could not extract text from resume")

    # Embed
    embedding = embedding_model.embed_text(text)

    # Store in vector DB
    metadata = {"filename": file.filename, "path": dest}
    vector_store.add_document(collection_name="resumes", doc_id=uid, document=text, metadata=metadata, embedding=embedding)

    return JSONResponse({"id": uid, "filename": file.filename})

@router.post('/upload-job')
async def upload_job(title: str = Form(...), description: str = Form(...)):
    uid = str(uuid.uuid4())
    doc = f"{title}\n\n{description}"
    embedding = embedding_model.embed_text(doc)
    metadata = {"title": title}
    vector_store.add_document(collection_name="jobs", doc_id=uid, document=doc, metadata=metadata, embedding=embedding)
    return JSONResponse({"id": uid, "title": title})

@router.post('/rank-candidates')
async def rank_candidates(job_text: str = Form(None), job_id: str = Form(None), top_k: int = Form(10)):
    if not job_text and not job_id:
        raise HTTPException(status_code=400, detail="Provide job_text or job_id")

    if job_id:
        # retrieve job doc to use text
        job = vector_store.get_document(collection_name="jobs", doc_id=job_id)
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        query_text = job.get("document")
    else:
        query_text = job_text

    query_embedding = embedding_model.embed_text(query_text)
    results = vector_store.query_collection(collection_name="resumes", query_embedding=query_embedding, n_results=top_k)

    # modular ranking / scoring (placeholder)
    ranked = rank_results(results, query_embedding)

    return JSONResponse({"results": ranked})
