from database import SessionLocal, Detalle_productoInv
class ManagerDetalleProdInv:
    def __init__ (self, db):
        self.db = db
    def crear_detalle_prod_inv(self, id_producto, cantidad_actual):
        nuevo_detalle = Detalle_productoInv(id_producto=id_producto, cantidad_actual=cantidad_actual)
        self.db.add(nuevo_detalle)
        self.db.commit()
        self.db.refresh(nuevo_detalle)
        return nuevo_detalle
    def obtener_detalle_prod_inv_id(self, id_detalle):
        return self.db.query(Detalle_productoInv).filter(Detalle_productoInv.id_detalle == id_detalle).first()
    def actualizar_detalle_prod_inv(self, id_detalle, id_producto, cantidad_actual):
        detalle = self.obtener_detalle_prod_inv_id(id_detalle)
        if detalle:
            detalle.id_producto = id_producto
            detalle.cantidad_actual = cantidad_actual
            self.db.commit()
            self.db.refresh(detalle)
            return detalle
        return None
    def eliminar_detalle_prod_inv(self, id_detalle):
        detalle = self.obtener_detalle_prod_inv_id(id_detalle)
        if detalle:
            self.db.delete(detalle)
            self.db.commit()
            return detalle
        return None
    def obtener_todos_detalle_prod_inv(self):
        return self.db.query(Detalle_productoInv).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerDetalleProdInv(db)

    # Crear un nuevo detalle de producto en inventario
    nuevo_detalle = crud.crear_detalle_prod_inv(1, 100)

    # Actualizar un detalle de producto en inventario existente
    actualizado = crud.actualizar_detalle_prod_inv(nuevo_detalle.id_detalle, 1, 150)

    # Obtener todos los detalles de productos en inventario
    todos_detalles = crud.obtener_todos_detalle_prod_inv()

    # Eliminar un detalle de producto en inventario
    #eliminado = crud.eliminar_detalle_prod_inv(actualizado.id_detalle)

    db.close()