from database import SessionLocal, Estado

class ManagerEstado:
    def __init__ (self, db):
        self.db = db
    def crear_estado(self, nombre):
        nuevo_estado = Estado(nombre=nombre)
        self.db.add(nuevo_estado)
        self.db.commit()
        self.db.refresh(nuevo_estado)
        return nuevo_estado
    def obtener_estado_id(self, id_estado):
        return self.db.query(Estado).filter(Estado.id_estado == id_estado).first()
    def actualizar_estado(self, id_estado, nombre):
        estado = self.obtener_estado_id(id_estado)
        if estado:
            estado.nombre = nombre
            self.db.commit()
            self.db.refresh(estado)
            return estado
        return None
    def eliminar_estado(self, id_estado):
        estado = self.obtener_estado_id(id_estado)
        if estado:
            self.db.delete(estado)
            self.db.commit()
            return True
        return False
    def obtener_todos_estados(self):
        return self.db.query(Estado).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerEstado(db)

    # Crear un nuevo estado
    nuevo_estado = crud.crear_estado("Ciudad de México")

    # Actualizar un estado existente
    #actualizado = crud.actualizar_estado(nuevo_estado.id_estado, "Estado Actualizado")

    # Obtener todos los estados
    #todos_estados = crud.obtener_todos_estados()

    # Eliminar un estado
    #eliminado = crud.eliminar_estado(actualizado.id_estado)

    db.close()
    