from database import SessionLocal, Municipio
class ManagerMunicipio:
    def __init__(self, db):
        self.db = db
    def crear_municipio(self, nombre, id_estado):
        nuevo_municipio = Municipio(nombre=nombre, id_estado=id_estado)
        self.db.add(nuevo_municipio)
        self.db.commit()
        self.db.refresh(nuevo_municipio)
        return nuevo_municipio
    def obtener_municipio_id(self, id_municipio):
        return self.db.query(Municipio).filter(Municipio.id_municipio == id_municipio).first()
    def actualizar_municipio(self, id_municipio, nombre, id_estado):
        municipio = self.obtener_municipio_id(id_municipio)
        if municipio:
            municipio.nombre = nombre
            municipio.id_estado = id_estado
            self.db.commit()
            self.db.refresh(municipio)
            return municipio
        return None
    def eliminar_municipio(self, id_municipio):
        municipio = self.obtener_municipio_id(id_municipio)
        if municipio:
            self.db.delete(municipio)
            self.db.commit()
            return True
        return False
    def obtener_todos_municipios(self):
        return self.db.query(Municipio).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerMunicipio(db)

    # Crear un nuevo municipio
    nuevo_municipio = crud.crear_municipio("Nuevo Municipio", 1)

    # Actualizar un municipio existente
    actualizado = crud.actualizar_municipio(nuevo_municipio.id_municipio, "Municipio Actualizado", 1)

    # Obtener todos los municipios
    todos_municipios = crud.obtener_todos_municipios()

    # Eliminar un municipio
    #eliminado = crud.eliminar_municipio(actualizado.id_municipio)

    db.close()
