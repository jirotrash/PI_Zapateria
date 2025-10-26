from database import SesionLocal, Empleado


class ManagerEmpleado:

    def __init__(self, db) -> None:
        self.db = db

    def crearEmpleado(self, nombre, apellidoP, apellidoM, telefono, correo, direccion, id_municipio):
        nuevo_empleado = Empleado(nombre=nombre, apellidoP=apellidoP, apellidoM=apellidoM, telefono=telefono, correo=correo, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_empleado)
        self.db.commit()
        self.db.refresh(nuevo_empleado)
        return nuevo_empleado

    def obtener_empleado_id( self, id_empleado ):
        return self.db.query(Empleado).filter(Empleado.id_empleado == id_empleado).first()

    def actualizarEmpleado(self, id_empleado, nombre, apellidoP, apellidoM, telefono, correo, direccion, id_municipio):
        empleado = self.db.query(Empleado).filter(Empleado.id_empleado == id_empleado).first()
        if empleado:
            empleado.nombre = nombre
            empleado.apellidoP = apellidoP
            empleado.apellidoM = apellidoM
            empleado.telefono = telefono
            empleado.correo = correo
            empleado.direccion = direccion
            empleado.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(empleado)
            return empleado

    def eliminar_empleado(self,id_empleado):
        empleado = self.db.query(Empleado).filter(Empleado.id_empleado == id_empleado).first()
        if empleado:
            self.db.delete(empleado)
            self.db.commit()
            return empleado

    def obtener_todos_empleados(self):
        return self.db.query(Empleado).all()
        
           
if __name__ == "__main__":
    db = SesionLocal()

    crud = ManagerEmpleado()

    nuevo = crud.crearEmpleado("Susana","Lozano","Fuentes","7222222222","patito@gmail.com","5 de mayo",1)

    actualizar = crud.actualizarEmpleado(1,"Eveline","Lozano","Fuentes","7222222222","patito@gmail.com","5 de mayo",1)

    todos = crud.obtener_todos_empleados()

    eliminar = crud.eliminar_empleado(actualizar.id_empleado)

    db.close()








