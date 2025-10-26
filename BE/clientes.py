from database import SessionLocal, Clientes
class ManagerClientes:
    def __init__(self, db):
        self.db = db
    def crear_cliente(self, nombre, ap, am,telefono, edad,direccion, id_municipio):
        nuevo_cliente = Clientes(nombre=nombre, ap=ap, am=am, telefono=telefono, edad=edad, direccion=direccion, id_municipio=id_municipio)
        self.db.add(nuevo_cliente)
        self.db.commit()
        self.db.refresh(nuevo_cliente)
        return nuevo_cliente
    def obtener_cliente_id(self, id_cliente):
        return self.db.query(Clientes).filter(Clientes.id_cliente == id_cliente).first()
    def actualizar_cliente(self, id_cliente, nombre, ap, am, telefono, edad, direccion, id_municipio):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            cliente.nombre = nombre
            cliente.ap = ap
            cliente.am = am
            cliente.telefono = telefono
            cliente.edad = edad
            cliente.direccion = direccion
            cliente.id_municipio = id_municipio
            self.db.commit()
            self.db.refresh(cliente)
            return cliente
        return None 
    def eliminar_cliente(self, id_cliente):
        cliente = self.obtener_cliente_id(id_cliente)
        if cliente:
            self.db.delete(cliente)
            self.db.commit()
            return True
        return False
    def obtener_todos_clientes(self):
        return self.db.query(Clientes).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerClientes(db)

    # Crear un nuevo cliente
    nuevo_cliente = crud.crear_cliente("Issac", "Lopez", "Ruiz", "2345543", 20, "Calle Falsa 123", 1)

    # Actualizar un cliente existente
    #actualizado = crud.actualizar_cliente(nuevo_cliente.id_cliente, "Juan", "Pérez", "Gómez", "987654321", 31, "Calle Falsa 123", 1)

    # Obtener todos los clientes
    todos_clientes = crud.obtener_todos_clientes()

    # Eliminar un cliente
    #eliminado = crud.eliminar_cliente(actualizado.id_cliente)

    db.close()