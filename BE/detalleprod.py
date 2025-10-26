from database import SessionLocal, Detalle_Producto

class ManagerDetalleProducto:
    def __init__(self, db):
        self.db = db
    
    def crear_detalle_producto(self, id_producto, id_detventa, cantidadproducto):
        nuevo_detalle = Detalle_Producto(id_producto=id_producto, id_detventa=id_detventa, cantidadproducto=cantidadproducto)
        self.db.add(nuevo_detalle)
        self.db.commit()
        self.db.refresh(nuevo_detalle)
        return nuevo_detalle
    def obtener_detalle_producto_id(self, id_detalle):
        return self.db.query(Detalle_Producto).filter(Detalle_Producto.id_detalle == id_detalle).first()
    def actualizar_detalle_producto(self, id_detalle, id_producto, id_detventa, cantidadproducto):
        detalle = self.obtener_detalle_producto_id(id_detalle)
        if detalle:
            detalle.id_producto = id_producto
            detalle.id_detventa = id_detventa
            detalle.cantidadproducto = cantidadproducto
            self.db.commit()
            self.db.refresh(detalle)
            return detalle
        return None
    def eliminar_detalle_producto(self, id_detalle):
        detalle = self.obtener_detalle_producto_id(id_detalle)
        if detalle:
            self.db.delete(detalle)
            self.db.commit()
            return detalle
        return None
    def obtener_todos_detalle_productos(self):
        return self.db.query(Detalle_Producto).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerDetalleProducto(db)

    # Crear un nuevo detalle de producto
    nuevo_detalle = crud.crear_detalle_producto(1, 1, 10)

    # Actualizar un detalle de producto existente
    actualizado = crud.actualizar_detalle_producto(nuevo_detalle.id_detalle, 2, 2, 20)

    # Obtener todos los detalles de productos
    todos_detalles = crud.obtener_todos_detalle_productos()

    # Eliminar un detalle de producto
    #eliminado = crud.eliminar_detalle_producto(actualizado.id_detalle)

    db.close()