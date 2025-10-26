from database import SessionLocal, Sucursal

class ManagerSucursal:
    def __init__(self, db):
        self.db = db
    def crear_sucursal(self, nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio):
        nueva_sucursal = Sucursal(nombre=nombre, num_sucursal=num_sucursal, direccion=direccion,
                                  telefono=telefono, id_empleado=id_empleado, id_municipio=id_municipio)
        self.db.add(nueva_sucursal)
        self.db.commit()
        self.db.refresh(nueva_sucursal)
        return nueva_sucursal
    def obtener_sucursal_id(self, id_sucursal):
        return self.db.query(Sucursal).filter(Sucursal.id_sucursal == id_sucursal).first()
    def actualizar_sucursal(self, id_sucursal, nombre, num_sucursal, direccion, telefono, id_empleado, id_municipio):
        sucursal = self.obtener_sucursal_id(id_sucursal)
        if sucursal:
            sucursal.nombre = nombre
            sucursal.num_sucursal = num_sucursal
            sucursal.direccion = direccion
            sucursal.telefono = telefono
            sucursal.id_empleado = id_empleado
            sucursal.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(sucursal)
            return sucursal
        return None
    def eliminar_sucursal(self, id_sucursal):
        sucursal = self.obtener_sucursal_id(id_sucursal)
        if sucursal:
            self.db.delete(sucursal)
            self.db.commit()
            return True
        return False
    def obtener_todas_sucursales(self):
        return self.db.query(Sucursal).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerSucursal(db)

    # Crear una nueva sucursal
    nueva_sucursal = crud.crear_sucursal("Sucursal 1", 1, "Direccion 1", "123456789", 1, 1)

    # Actualizar una sucursal existente
    actualizado = crud.actualizar_sucursal(nueva_sucursal.id_sucursal, "Sucursal 1 Actualizada", 1, "Direccion 1 Actualizada", "987654321", 1, 1)

    # Obtener todas las sucursales
    todas_sucursales = crud.obtener_todas_sucursales()

    # Eliminar una sucursal
    #eliminado = crud.eliminar_sucursal(actualizado.id_sucursal)

    db.close()