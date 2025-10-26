from database import SessionLocal, Provedores

class ManagerProvedores:
    def __init__(self,db):
        self.db = db
    
    def crear_provedores(self, nombre, telefono, direccion, id_municipio, id_matprima):
        nuevo_provedores = Provedores(nombre=nombre, telefono=telefono, direccion=direccion,
                                    id_municipio=id_municipio, id_matprima=id_matprima)
        self.db.add(nuevo_provedores)
        self.db.commit()
        self.db.refresh(nuevo_provedores)
        return nuevo_provedores

    def obtener_provedores_id(self, id_provedor):
        return self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()

    def actualizar_provedores(self, id_provedor, nombre, telefono, direccion, id_municipio, id_matprima):
        provedores = self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()
        if provedores:
            provedores.nombre = nombre
            provedores.telefono = telefono
            provedores.direccion = direccion
            provedores.id_municipio = id_municipio
            provedores.id_matprima = id_matprima
            self.db.commit()
            self.db.refresh(provedores)
            return provedores
    def eliminar_provedores(self, id_provedor):
        provedores = self.db.query(Provedores).filter(Provedores.id_provedor == id_provedor).first()
        if provedores:
            self.db.delete(provedores)
            self.db.commit()
            return provedores
    def obtener_todos_provedores(self):
        return self.db.query(Provedores).all()
    
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerProvedores(db)

    # Crear un nuevo proveedor
    nuevo_provedor = crud.crear_provedores("Proveedor A", 1234567890, "Calle Falsa 123", 1, 1)

    # Actualizar un proveedor existente
    actualizado = crud.actualizar_provedores(nuevo_provedor.id_provedor, "Proveedor A Actualizado", 9876543210, "Calle Verdadera 456", 1, 1)

    # Obtener todos los proveedores
    todos_proveedores = crud.obtener_todos_provedores()

    # Eliminar un proveedor
    #eliminado = crud.eliminar_provedores(actualizado.id_provedor)

    db.close()