from database import SessionLocal, Ventas
class ManagerVentas:
    def __init__(self, db):
        self.db = db
    def crear_venta(self, total, cantidad, fecha, hora, id_detventa):
        nueva_venta = Ventas(total=total, cantidad=cantidad, fecha=fecha, hora=hora, id_detventa=id_detventa)
        self.db.add(nueva_venta)
        self.db.commit()
        self.db.refresh(nueva_venta)
        return nueva_venta
    def obtener_venta_id(self, id_venta):
        return self.db.query(Ventas).filter(Ventas.id_venta == id_venta).first()
    def actualizar_venta(self, id_venta, total, cantidad, fecha, hora, id_detventa):
        venta = self.obtener_venta_id(id_venta)
        if venta:
            venta.total = total
            venta.cantidad = cantidad
            venta.fecha = fecha
            venta.hora = hora
            venta.id_detventa = id_detventa
            self.db.commit()
            self.db.refresh(venta)
            return venta
        return None
    def eliminar_venta(self, id_venta):
        venta = self.obtener_venta_id(id_venta)
        if venta:
            self.db.delete(venta)
            self.db.commit()
            return True
        return False
    def obtener_todas_ventas(self):
        return self.db.query(Ventas).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerVentas(db)

    # Crear una nueva venta
    nueva_venta = crud.crear_venta(100.0, 2, '2023-10-01', '12:00:00', 1)

    # Actualizar una venta existente
    #actualizado = crud.actualizar_venta(nueva_venta.id_venta, 120.0, 3, '2023-10-02', '13:00:00', 2)

    # Obtener todas las ventas
    todas_ventas = crud.obtener_todas_ventas()

    # Eliminar una venta
    #eliminado = crud.eliminar_venta(actualizado.id_venta)

    db.close()