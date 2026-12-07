from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return{"Hello":"World"}

@app.get('/echo')
def echo(echo:str)->dict:
    return {"echo":echo}

@app.get('/health')
def health()->dict:  #배포했을 때 포트가 살아있는지 확인
    return {"status":"ok"}

