from database import SessionLocal, Inventario

class ManagerInventario:
    def __init__(self, db):
        self.db = db
    
    def crear_inventario(self, id_producto, cantminima, cantmaxima):
        nuevo_inventario = Inventario(id_producto=id_producto, cantminima=cantminima, cantmaxima=cantmaxima)
        self.db.add(nuevo_inventario)
        self.db.commit()
        self.db.refresh(nuevo_inventario)
        return nuevo_inventario
    
    def obtener_inventario_id(self, id_inventario):
        return self.db.query(Inventario).filter(Inventario.id_inventario == id_inventario).first()
    def actualizar_inventario(self, id_inventario, id_producto, cantminima, cantmaxima):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            inventario.id_producto = id_producto
            inventario.cantminima = cantminima
            inventario.cantmaxima = cantmaxima
            self.db.commit()
            self.db.refresh(inventario)
            return inventario
        return None

    def eliminar_inventario(self, id_inventario):
        inventario = self.obtener_inventario_id(id_inventario)
        if inventario:
            self.db.delete(inventario)
            self.db.commit()
            return inventario
        return None

    def obtener_todos_inventarios(self):
        return self.db.query(Inventario).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerInventario(db)

    # Crear un nuevo inventario
    nuevo_inventario = crud.crear_inventario(1, 10, 100)

    # Actualizar un inventario existente
    actualizado = crud.actualizar_inventario(nuevo_inventario.id_inventario, 2, 20, 200)

    # Obtener todos los inventarios
    todos_inventarios = crud.obtener_todos_inventarios()

    # Eliminar un inventario
    #eliminado = crud.eliminar_inventario(actualizado.id_inventario)

    db.close()