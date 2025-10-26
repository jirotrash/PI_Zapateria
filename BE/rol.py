from database import SessionLocal, Rol

class ManagerRol:
    def __init__(self, db):
        self.db = db
    
    def crear_rol(self, id_rol, tipo_rol):
        nuevo_rol = Rol(id_rol=id_rol, tipo_rol=tipo_rol)
        self.db.add(nuevo_rol)
        self.db.commit()
        self.db.refresh(nuevo_rol)
        return nuevo_rol

    def obtener_rol_id(self, id_rol):
        return self.db.query(Rol).filter(Rol.id_rol == id_rol).first()
    
    def actualizar_rol(self, id_rol, tipo_rol):
        rol = self.obtener_rol_id(id_rol)
        if rol:
            rol.tipo_rol = tipo_rol
            self.db.commit()
            self.db.refresh(rol)
            return rol
        return None
    
    def eliminar_rol(self, id_rol):
        rol = self.obtener_rol_id(id_rol)
        if rol:
            self.db.delete(rol)
            self.db.commit()
            return rol
        return None
    def obtener_todos_roles(self):
        return self.db.query(Rol).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerRol(db)

    # Crear un nuevo rol
    nuevo_rol = crud.crear_rol(1, "Administrador")

    # Actualizar un rol existente
    #actualizado = crud.actualizar_rol(nuevo_rol.id_rol, "Usuario")

    # Obtener todos los roles
    todos_roles = crud.obtener_todos_roles()

    # Eliminar un rol
    #eliminado = crud.eliminar_rol(actualizado.id_rol)

    db.close()