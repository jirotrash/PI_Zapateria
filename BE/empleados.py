from database import SessionLocal, Empleados
class ManagerEmpleados:
    def __init__(self, db):
        self.db = db
    def crear_empleado(self, nombre, ap, am, puesto, direccion, id_municipio):
        nuevo_empleado = Empleados(nombre=nombre, ap=ap, am=am, puesto=puesto, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_empleado)
        self.db.commit()
        self.db.refresh(nuevo_empleado)
        return nuevo_empleado
    def obtener_empleado_id(self, id_empleado):
        return self.db.query(Empleados).filter(Empleados.id_empleado == id_empleado).first()
    def actualizar_empleado(self, id_empleado, nombre, ap, am, puesto, direccion, id_municipio):
        empleado = self.obtener_empleado_id(id_empleado)
        if empleado:
            empleado.nombre = nombre
            empleado.ap = ap
            empleado.am = am
            empleado.puesto = puesto
            empleado.direccion = direccion
            empleado.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(empleado)
            return empleado
        return None
    def eliminar_empleado(self, id_empleado):
        empleado = self.obtener_empleado_id(id_empleado)
        if empleado:
            self.db.delete(empleado)
            self.db.commit()
            return True
        return False
    def obtener_todos_empleados(self):
        return self.db.query(Empleados).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerEmpleados(db)

    # Crear un nuevo empleado
    nuevo_empleado = crud.crear_empleado("Ariel", "Pérez", "Gómez", "Vendedor", "1 de Mayo", 1)

    # Actualizar un empleado existente
    #actualizado = crud.actualizar_empleado(nuevo_empleado.id_empleado, "Juan", "Pérez", "Gómez", "Director", "Calle Falsa 123", 1)

    # Obtener todos los empleados
    todos_empleados = crud.obtener_todos_empleados()

    # Eliminar un empleado
    #eliminado = crud.eliminar_empleado(actualizado.id_empleado)

    db.close()