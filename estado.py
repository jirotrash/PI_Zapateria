from database import SessionLocal, Estado 

class ManagerEstado:
    def __init__(self, db) -> None:
        self.db = db

    def crear_estado( self, nombre: str): 
        nuevo_estado = Estado(nombre=nombre) 
        self.db.add(nuevo_estado) 
        self.db.commit() 
        self.db.refresh(nuevo_estado) 
        return nuevo_estado

    def obtener_estado_por_id(self, estado_id: int): 
        return self.db.query(Estado).filter(Estado.id_estado == estado_id).first()

    def actualizar_estado( self, estado_id: int, nuevo_nombre: str): 
        estado = self.db.query(Estado).filter(Estado.id_estado == estado_id).first() 
        if estado: 
            estado.nombre = nuevo_nombre
            self.db.commit() 
            self.db.refresh(estado) 
            return estado

    def eliminar_estado(self, estado_id: int): 
        estado = self.db.query(Estado).filter(Estado.id_estado == estado_id).first() 
        if estado: 
            self.db.delete(estado) 
            self.db.commit() 
            return estado

    def obtener_todos_los_estados(self): 
        return self.db.query(Estado).all()


if __name__ == "__main__":

    db = SessionLocal()

    crud = ManagerEstado(db)

    # Crear un nuevo estado
    nuevo = crud.crear_estado("Sonora")
    print("Estado creado:", nuevo.id_estado, nuevo.nombre)

    # Obtener estado por ID
    estado = crud.obtener_estado_por_id(nuevo.id_estado)
    print("Estado obtenido:", estado.id_estado, estado.nombre)

    # Actualizar estado
    actualizado = crud.actualizar_estado(estado.id_estado, "Chiapas")
    print("Estado actualizado:", actualizado.id_estado, actualizado.nombre)

    # Obtener todos los estados
    todos = crud.obtener_todos_los_estados()
    print("Todos los estados:", [(e.id_estado, e.nombre) for e in todos])

    # Eliminar estado
    eliminado = crud.eliminar_estado(estado.id_estado)
    print("Estado eliminado:", eliminado.id_estado if eliminado else "No encontrado")

    db.close()
