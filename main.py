
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import sqlite3

app = FastAPI()

class Crypto(BaseModel):
    coin : str = Field(min_length=2)
    price : float = Field(gt=0)

    @field_validator('coin')
    def validate_coin(cls, v):
        if not v.isalpha():
            raise ValueError('Coin name must contain only letters')
        return v.lower()
    
def init_db():
    conn = sqlite3.connect('crypto.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS crypto
                      (coin TEXT, price REAL)''')
    conn.commit()
    conn.close()

init_db()

def get_db():
    conn = sqlite3.connect('crypto.db')
    return conn, conn.cursor()

@app.post("/add")
def add_crypto(data: Crypto):
    try: 
        conn, cursor = get_db()
        cursor.execute('''CREATE TABLE IF NOT EXISTS crypto
                        (coin TEXT, price REAL)''')
        cursor.execute("INSERT INTO crypto (coin, price) VALUES (?, ?)", (data.coin, data.price))
        conn.commit()
        conn.close()
        return {"message": "Data stored successfully", "data" : data}
    except Exception as e:
        return {"message": "An error occurred", "error": str(e)}

@app.get("/all")
def get_data():
    try:
        conn = sqlite3.connect('crypto.db')
        cursor = conn.cursor()
    except Exception as e:
        return {"message": "An error occurred", "error": str(e)}
    cursor.execute("SELECT * FROM crypto")
    rows = cursor.fetchall()
    conn.close()
    return [{"coin": row[0], "price": row[1]} for row in rows]
    
@app.get("/get")
def get_crypto(coin: str):
    try:
        conn, cursor = get_db()
        cursor.execute("SELECT price FROM crypto WHERE coin = ?", (coin,))
        result = cursor.fetchone()
    except Exception as e:
        return {"message": "An error occurred", "error": str(e)}
    conn.close()
    if result:
        return {"coin": coin, "price": result[0]}
    else:
        return {"message": "Coin not found"}

@app.delete("/delete/{coin}")
def delete_crypto(coin: str):
    try:
        conn, cursor = get_db()
        cursor.execute("DELETE FROM crypto WHERE coin = ?", (coin,))
        conn.commit()
        conn.close()
        return {"message": "Coin deleted successfully"}
    except Exception as e:
        return {"message": "An error occurred", "error": str(e)}
