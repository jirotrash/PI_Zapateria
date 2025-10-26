from database import SessionLocal, Productos

class ManagerProductos:
    def __init__(self, db):
        self.db = db

    def crear_productos(self, nombre, descripcion, precio, talla, modelo):
        nuevo_producto = Productos(nombre=nombre, descripcion=descripcion, precio=precio, talla=talla, modelo=modelo)
        self.db.add(nuevo_producto)
        self.db.commit()
        self.db.refresh(nuevo_producto)
        return nuevo_producto
    def obtener_producto_id(self, id_producto):
        return self.db.query(Productos).filter(Productos.id_producto == id_producto).first()
    def actualizar_productos(self, id_producto, nombre, descripcion, talla, modelo):
        producto = self.obtener_producto_id(id_producto)
        if producto:
            producto.nombre = nombre
            producto.descripcion = descripcion
            producto.talla = talla
            producto.modelo = modelo
            self.db.commit()
            self.db.refresh(producto)
            return producto
        return None
    def eliminar_productos(self, id_producto):
        producto = self.obtener_producto_id(id_producto)
        if producto:
            self.db.delete(producto)
            self.db.commit()
            return producto
        return None
    def obtener_todos_productos(self):
        return self.db.query(Productos).all()
if __name__ == "__main__":
    db = SessionLocal()

    crud = ManagerProductos(db)

    # Crear un nuevo producto
    nuevo_producto = crud.crear_productos("Producto A", "Descripción del Producto A","10", "M", "Modelo X")

    # Actualizar un producto existente
    actualizado = crud.actualizar_productos(nuevo_producto.id_producto, "Producto A Actualizado", "Nueva Descripción", "L", "Modelo Y")

    # Obtener todos los productos  
    todos_productos = crud.obtener_todos_productos()

    # Eliminar un producto
    #eliminado = crud.eliminar_productos(actualizado.id_producto)

    db.close()