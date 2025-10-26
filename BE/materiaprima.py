from database import SessionLocal, MateriaPrima

class ManagerMateriaPrima:
    def __init__(self, db):
        self.db = db
    
    def crear_materia_prima(self,nombre, tipo, cantidad_matprima, id_producto):
        nueva_materia_prima = MateriaPrima(nombre=nombre, tipo=tipo, cantidad_matprima=cantidad_matprima,
                                           id_producto=id_producto)
        self.db.add(nueva_materia_prima)
        self.db.commit()
        self.db.refresh(nueva_materia_prima)
        return nueva_materia_prima
    
    
    def obtener_materia_prima_id(self, id_matprima):
        return self.db.query(MateriaPrima).filter(MateriaPrima.id_matprima == id_matprima).first()
    
    def actualizar_materia_prima(self, id_matprima, nombre, tipo, cantidad_matprima, id_producto):
        materia_prima = self.obtener_materia_prima_id(id_matprima)
        if materia_prima:
            materia_prima.nombre = nombre
            materia_prima.tipo = tipo
            materia_prima.cantidad_matprima = cantidad_matprima
            materia_prima.id_producto = id_producto
            self.db.commit()
            self.db.refresh(materia_prima)
            return materia_prima
        return None
    def eliminar_materia_prima(self, id_matprima):
        materia_prima = self.obtener_materia_prima_id(id_matprima)
        if materia_prima:
            self.db.delete(materia_prima)
            self.db.commit()
            return materia_prima
        return None
    def obtener_todas_materias_primas(self):
        return self.db.query(MateriaPrima).all()
    
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerMateriaPrima(db)

    # Crear una nueva materia prima
    nueva_materia_prima = crud.crear_materia_prima("Materia Prima A", "Tipo A", 100.0, 1)

    # Actualizar una materia prima existente
    actualizado = crud.actualizar_materia_prima(nueva_materia_prima.id_matprima, "Materia Prima A Actualizada", "Tipo B", 150.0, 1)

    # Obtener todas las materias primas
    todas_materias_primas = crud.obtener_todas_materias_primas()

    # Eliminar una materia prima
    #eliminado = crud.eliminar_materia_prima(actualizado.id_matprima)

    db.close()