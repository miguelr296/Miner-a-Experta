from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Nodo:
    id:str
    x:float
    y:float
    z:float
    nivel:int
    tipo:str

@dataclass(frozen=True)
class Arista:
    id: str
    desde: Nodo
    hasta: Nodo
    labor: str = "galeria"

    @property
    def longitud(self) -> float:
        return math.dist((self.desde.x, self.desde.y, self.desde.z), (self.hasta.x, self.hasta.y, self.hasta.z))

class Mina:
    def __init__(self, nombre: str, altura_nivel_m: float):
        self.nombre = nombre
        self.altura_nivel_m = altura_nivel_m
        self.nodos: dict[str, Nodo] = {}
        self.aristas: dict[str, Arista] = {}
        self.adyacencia: dict[str, list[Arista]] = {}

    def agregar_nodo(self, nodo_id: str, x: float, y: float, nivel: int, tipo: str) -> Nodo:
        if nodo_id in self.nodos:
            raise ValueError(f"El id: {nodo_id} ya está registrado, prueba otro")
        z = -(nivel - 1) * self.altura_nivel_m
        nodo = Nodo(nodo_id, x, y, z, nivel, tipo)
        self.nodos[nodo_id] = nodo
        self.adyacencia[nodo_id] = []
        return nodo

    def agregar_arista(self, arista_id: str, desde_id: str, hasta_id: str, labor: str = "galeria") -> Arista:
        if arista_id in self.aristas: 
            raise ValueError(f"El id {arista_id} ya existe, prueba otro.")
        if desde_id not in self.nodos:
            raise ValueError(f"El nodo {desde_id} no existe.")
        if hasta_id not in self.nodos:
            raise ValueError(f"El nodo {hasta_id} no existe.")
        if desde_id == hasta_id:
            raise ValueError("Extremos iguales.")
        if any({a.desde.id, a.hasta.id} == {desde_id, hasta_id} for a in self.aristas.values()):
            raise ValueError("Ya existe una arista que comunica esos nodos.")
        arista = Arista(id=arista_id, desde=self.nodos[desde_id], hasta=self.nodos[hasta_id], labor=labor)
        self.aristas[arista_id] = arista
        self.adyacencia[desde_id].append(arista)
        self.adyacencia[hasta_id].append(arista)
        return arista

    def vecinos(self, nodo_id: str) -> list[tuple[Arista, Nodo]]:
        if nodo_id not in self.nodos: 
            raise ValueError(f"El nodo {nodo_id} no existe")
        aristas = self.adyacencia[nodo_id]
        vecinos: list[tuple[Arista, Nodo]] = []
        for arista in aristas:
            if arista.hasta.id == nodo_id:
                nodo_extremo = arista.desde
            else:
                nodo_extremo = arista.hasta
            vecinos.append((arista, nodo_extremo)) 
        return vecinos

