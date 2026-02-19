from fastapi import FastAPI, UploadFile
import shutil
from workflow import run_workflow

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Moose AI Workflow Running"}

@app.post("/upload")
async def upload_file(file: UploadFile):

    print("Upload endpoint triggered")

    if not file.filename.endswith(".csv"):
        return {"error": "Only CSV files allowed"}

    # Save uploaded file
    upload_path = "sample_data/uploaded_products.csv"

    with open(upload_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    run_workflow(upload_path)

    print("Workflow finished")

    return {"message": "Workflow executed successfully"}
