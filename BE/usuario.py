from database import SessionLocal, Usuario

class ManagerUsuario:
    def __init__(self, db):
        self.db = db
        
    def crear_usuario(self, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        nuevo_usuario = Usuario(nombre=nombre, contraseña=contraseña, correo=correo,
                                id_empleado=id_empleado, id_cliente=id_cliente, id_rol=id_rol)
        self.db.add(nuevo_usuario)
        self.db.commit()
        self.db.refresh(nuevo_usuario)
        return nuevo_usuario
    
    def obtener_usuario_id(self, id_usuario):
        return self.db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
    def actualizar_usuario(self, id_usuario, nombre, contraseña, correo, id_empleado, id_cliente, id_rol):
        usuario = self.obtener_usuario_id(id_usuario)
        if usuario:
            usuario.nombre = nombre
            usuario.contraseña = contraseña
            usuario.correo = correo
            usuario.id_empleado = id_empleado
            usuario.id_cliente = id_cliente
            usuario.id_rol = id_rol
            self.db.commit()
            self.db.refresh(usuario)
            return usuario
        return None
    def eliminar_usuario(self, id_usuario):
        usuario = self.obtener_usuario_id(id_usuario)
        if usuario:
            self.db.delete(usuario)
            self.db.commit()
            return usuario
        return None
    def obtener_todos_usuarios(self):
        return self.db.query(Usuario).all()
    
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerUsuario(db)

    # Crear un nuevo usuario
    nuevo_usuario = crud.crear_usuario("Isaac Lopez", "contraseña123", "tortademalperez@example.com", None,2, 1)
    # Actualizar un usuario existente
    #actualizado = crud.actualizar_usuario(nuevo_usuario.id_usuario, "Juan Perez Actualizado", "nueva_contraseña456", "juan.perez.nuevo@example.com", 2, 2, 2)
    # Obtener todos los usuarios
    todos_usuarios = crud.obtener_todos_usuarios()
    # Eliminar un usuario
    #eliminado = crud.eliminar_usuario(actualizado.id_usuario)
    
    db.close()