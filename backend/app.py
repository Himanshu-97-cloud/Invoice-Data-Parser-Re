from fastapi import FastAPI, UploadFile, Response
from backend.main import jsonExcelOutput

app = FastAPI()

@app.get('/')
def home():
    return {'message' : 'hello world'}


@app.post('/upload')
async def upload_file(file : UploadFile):
    # File is readed and it's content is returned as Bytes
    data = await file.read()

    # Using our jsonExcelOutput fun() , sending Bytes data and filename
    result = jsonExcelOutput(data, file.filename)

    return Response(
        content=result,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": 'attachment; filename="output.xlsx"'
        }
)
