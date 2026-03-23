from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from utils.file_parser import extract_text_from_file
from utils.analyzer import analyze_resume_and_jd

app = FastAPI(title="Resume Analyzer ML Service")


@app.get("/")
def home():
    return {"message": "ML service is running"}


@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    jobDescription: str = Form(...)
):
    try:
        file_bytes = await resume.read()

        if not file_bytes:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")

        resume_text = extract_text_from_file(resume.filename, file_bytes)

        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="No readable text found in resume.")

        analysis_result = analyze_resume_and_jd(resume_text, jobDescription)

        return {
            "success": True,
            "message": "Analysis completed successfully",
            "data": {
                "filename": resume.filename,
                "resume_text": resume_text,
                **analysis_result
            }
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")