import pandas as pd
from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

CONNECTION_STRING = os.getenv("MONGO_URL")
DB_NAME = "delitos_caba_db"
COLLECTION_NAME = "delitos"

def cargar_datos():
    url = "https://github.com/ramadis/delitos-caba/releases/download/3.0/delitos.csv"
    df = pd.read_csv(url)

    columnas = ["id", "comuna", "barrio", "latitud", "longitud",
                "fecha", "hora", "tipo_delito", "cantidad_victimas"]
    df = df[columnas].dropna()

    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df = df[df["fecha"].dt.year == 2018]
    
    data = df.to_dict("records")

    client = MongoClient(CONNECTION_STRING)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    collection.delete_many({})
    collection.insert_many(data)
    print(f"Cargados {len(data)} registros en {DB_NAME}.{COLLECTION_NAME}")

if __name__ == "__main__":
    cargar_datos()