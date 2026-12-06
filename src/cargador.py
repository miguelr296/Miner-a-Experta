import json
from src.mina import Mina


def cargar_mina(ruta: str) -> Mina:
    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
        mina = Mina(nombre=datos["meta"]["nombre"], altura_nivel_m=datos["meta"]["altura_nivel_m"])
        for nodo in datos["nodos"]:
            mina.agregar_nodo(nodo_id=nodo["id"], x=nodo["x"], y=nodo["y"], nivel=nodo["nivel"], tipo=nodo["tipo"])
        for arista in datos["aristas"]:
            mina.agregar_arista(arista_id=arista["id"], desde_id=arista["desde"], hasta_id=arista["hasta"], labor=arista.get("labor", "galeria"))
    return mina


