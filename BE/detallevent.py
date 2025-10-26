from database import SessionLocal, DetalleVent
class ManagerDetalleVent:
    def __init__ (self, db):
        self.db = db
    def crear_detallevent(self, id_detventa, subtotal, iva):
        nuevo_detallevent = DetalleVent(id_detventa=id_detventa, subtotal=subtotal, iva=iva)
        self.db.add(nuevo_detallevent)
        self.db.commit()
        self.db.refresh(nuevo_detallevent)
        return nuevo_detallevent
    def obtener_detallevent_id(self, id_detventa):
        return self.db.query(DetalleVent).filter(DetalleVent.id_detventa == id_detventa).first()
    def actualizar_detallevent(self, id_detventa, subtotal, iva):
        detallevent = self.obtener_detallevent_id(id_detventa)
        if detallevent:
            detallevent.subtotal = subtotal
            detallevent.iva = iva
            self.db.commit()
            self.db.refresh(detallevent)
            return detallevent
        return None
    def eliminar_detallevent(self, id_detventa):
        detallevent = self.obtener_detallevent_id(id_detventa)
        if detallevent:
            self.db.delete(detallevent)
            self.db.commit()
            return detallevent
        return None
    def obtener_todos_detallevent(self):
        return self.db.query(DetalleVent).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerDetalleVent(db)

    # Crear un nuevo detalle de venta
    nuevo_detallevent = crud.crear_detallevent(1, 100.0, 16.0)

    # Actualizar un detalle de venta existente
    actualizado = crud.actualizar_detallevent(nuevo_detallevent.id_detventa, 120.0, 19.2)

    # Obtener todos los detalles de venta
    todos_detallevent = crud.obtener_todos_detallevent()

    # Eliminar un detalle de venta
    # eliminado = crud.eliminar_detallevent(actualizado.id_detventa)

    db.close()