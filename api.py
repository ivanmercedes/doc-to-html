from fastapi import FastAPI, UploadFile, File, HTTPException
import uvicorn
import shutil
import os
import uuid
import converter

app = FastAPI(title="Word to HTML Converter API")

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@app.post("/convert")
async def convert_docx(file: UploadFile = File(...)):
    if not file.filename.endswith('.docx'):
        raise HTTPException(status_code=400, detail="File must be a .docx document")
    
    # Generate a unique filename to avoid collisions
    file_id = str(uuid.uuid4())
    temp_filename = f"{file_id}_{file.filename}"
    temp_path = os.path.join(UPLOAD_DIR, temp_filename)
    
    try:
        # Save uploaded file
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Convert to HTML
        html_content = converter.convert_docx_to_html(temp_path)
        
        return {"filename": file.filename, "html": html_content}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    finally:
        # Clean up: remove the temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
