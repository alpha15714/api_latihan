from fastapi import FastAPI,HTTPException
import pandas as pd

app = FastAPI()

@app.get('/')
def getDataHome():
    return {
        "message": "Hello"
    }

@app.get('/data')
def getDataCsv():
    df = pd.read_csv('ecommerce.csv').head(10)
    return {
        "data" : df.to_dict(orient='records')
    }

@app.get('/data/{trx_id}')
def getId(trx_id: str):
    df = pd.read_csv('ecommerce.csv').head(10)
    # result = df[df['transaksi_id'] == trx_id]
    result = df.query(f"transaksi_id == '{trx_id}'")

    if result.empty:
        raise HTTPException(status_code = 404,detail = "data tidak ditemukan !")
    
    return {
        'data' : result.to_dict(orient = 'records')
    }