from sqlalchemy import Column, Integer, String, Float, Text, Date, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()

# -------------------- Conexión a la Base de Datos --------------------
DATABASE_URL = "mysql+pymysql://najimi:pass@127.0.0.1:3306/restaurante"
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# -------------------- Catálogos --------------------
class Estado(Base):
    __tablename__ = 'estado'
    id_estado = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    municipios = relationship("Municipio", back_populates="estado")

class Municipio(Base):
    __tablename__ = 'municipio'
    id_municipio = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    id_estado = Column(Integer, ForeignKey('estado.id_estado'), nullable=False)
    estado = relationship("Estado", back_populates="municipios")
    empleados = relationship("Empleado", back_populates="municipio")
    clientes = relationship("Cliente", back_populates="municipio")
    proveedores = relationship("Proveedor", back_populates="municipio")

# -------------------- Roles y Usuarios --------------------
class Rol(Base):
    __tablename__ = 'rol'
    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    usuarios = relationship("Usuario", back_populates="rol")

class Usuario(Base):
    __tablename__ = 'usuario'
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nombre_usuario = Column(String(100), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    id_rol = Column(Integer, ForeignKey('rol.id_rol'), nullable=False)
    id_empleado = Column(Integer, ForeignKey('empleado.id_empleado'), nullable=True)
    id_cliente = Column(Integer, ForeignKey('cliente.id_cliente'), nullable=True)
    rol = relationship("Rol", back_populates="usuarios")
    empleado = relationship("Empleado", back_populates="usuario", uselist=False)
    cliente = relationship("Cliente", back_populates="usuario", uselist=False)

# -------------------- Personas --------------------
class Empleado(Base):
    __tablename__ = 'empleado'
    id_empleado = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    apellidoP = Column(String(100), nullable=False)
    apellidoM = Column(String(100), nullable=False)
    telefono = Column(String(20))
    correo = Column(String(100))
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'), nullable=False)
    municipio = relationship("Municipio", back_populates="empleados")
    pedidos = relationship("Pedido", back_populates="empleado")
    usuario = relationship("Usuario", back_populates="empleado", uselist=False)

class Cliente(Base):
    __tablename__ = 'cliente'
    id_cliente = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    apellidoP = Column(String(100), nullable=False)
    apellidoM = Column(String(100), nullable=False)
    telefono = Column(String(20))
    correo = Column(String(100))
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'), nullable=False)
    municipio = relationship("Municipio", back_populates="clientes")
    pedidos = relationship("Pedido", back_populates="cliente")
    usuario = relationship("Usuario", back_populates="cliente", uselist=False)

# -------------------- Productos e Ingredientes --------------------
class Producto(Base):
    __tablename__ = 'producto'
    id_producto = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text)
    precio = Column(Float, nullable=False)
    detalles = relationship("DetallePedido", back_populates="producto")
    ingredientes = relationship("ProductoIngrediente", back_populates="producto")

class Ingrediente(Base):
    __tablename__ = 'ingrediente'
    id_ingrediente = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    unidad_medida = Column(String(50), nullable=False)
    cantidad = Column(Float, nullable=False)
    productos = relationship("ProductoIngrediente", back_populates="ingrediente")

class ProductoIngrediente(Base):
    __tablename__ = 'producto_ingrediente'
    id_producto = Column(Integer, ForeignKey('producto.id_producto'), primary_key=True)
    id_ingrediente = Column(Integer, ForeignKey('ingrediente.id_ingrediente'), primary_key=True)
    cantidad = Column(Float, nullable=False)
    producto = relationship("Producto", back_populates="ingredientes")
    ingrediente = relationship("Ingrediente", back_populates="productos")

# -------------------- Proveedores --------------------
class Proveedor(Base):
    __tablename__ = 'proveedor'
    id_proveedor = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(String(20))
    correo = Column(String(100))
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'), nullable=False)
    municipio = relationship("Municipio", back_populates="proveedores")

# -------------------- Pedidos --------------------
class Pedido(Base):
    __tablename__ = 'pedido'
    id_pedido = Column(Integer, primary_key=True, autoincrement=True)
    fecha = Column(Date, nullable=False)
    id_cliente = Column(Integer, ForeignKey('cliente.id_cliente'), nullable=False)
    id_empleado = Column(Integer, ForeignKey('empleado.id_empleado'), nullable=False)
    estado = Column(String(50), nullable=False)
    cliente = relationship("Cliente", back_populates="pedidos")
    empleado = relationship("Empleado", back_populates="pedidos")
    detalles = relationship("DetallePedido", back_populates="pedido")

class DetallePedido(Base):
    __tablename__ = 'detalle_pedido'
    id_detalle_pedido = Column(Integer, primary_key=True, autoincrement=True)
    id_pedido = Column(Integer, ForeignKey('pedido.id_pedido'), nullable=False)
    id_producto = Column(Integer, ForeignKey('producto.id_producto'), nullable=False)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    pedido = relationship("Pedido", back_populates="detalles")
    producto = relationship("Producto", back_populates="detalles")

# -------------------- Crear Tablas --------------------
if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas correctamente en la base de datos MariaDB.")

