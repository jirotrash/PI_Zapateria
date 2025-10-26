from sqlalchemy import Column, Integer, String, Float, Text, Date, DateTime, Time, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()

DATABASE_URL = "mysql+pymysql://root:@127.0.0.1:3306/zapateriabd"
# Aumenta el pool de conexiones para evitar errores de Timeout
engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_size=20,      # Número de conexiones en el pool
    max_overflow=30    # Conexiones extra permitidas
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Provedores(Base):
    __tablename__ = 'provedores'
    id_provedor = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(Integer)
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'), nullable=False)
    id_matprima = Column(Integer, ForeignKey('materiaprima.id_matprima'), nullable=False)
    #                         clase                       tabla
    municipio = relationship("Municipio", back_populates="provedores")
    materiaprima = relationship("MateriaPrima", back_populates="provedores")
    
class MateriaPrima(Base):
    __tablename__ = 'materiaprima'
    id_matprima = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    tipo = Column(String(50), nullable=False)
    cantidad_matprima = Column(Float, nullable=False)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'), nullable=False)
    producto = relationship("Productos", back_populates="productos_materiaprima")
    provedores = relationship("Provedores", back_populates="materiaprima")
    
class Detalle_Producto(Base):
    __tablename__ = 'detalle_producto'
    id_detalle = Column(Integer, primary_key=True, autoincrement=True)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'), nullable=False)
    id_detventa = Column(Integer, ForeignKey('detalle_venta.id_detventa'), nullable=False)  # <-- NUEVO CAMPO
    
    producto = relationship("Productos", back_populates="detalle_producto")
    detalle_venta = relationship("DetalleVent", back_populates="detalle_productos")  # <-- NUEVA RELACIÓN
    cantidadproducto = Column(Float, nullable=False)

class Usuario(Base):
    __tablename__ = 'usuario'
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False, unique=True)
    contraseña = Column(String(100), nullable=False)
    correo = Column(String(100), nullable=False, unique=True)
    id_empleado = Column(Integer, ForeignKey('empleados.id_empleado'), nullable=True)
    id_cliente = Column(Integer, ForeignKey('clientes.id_cliente'), nullable=True)
    id_rol = Column(Integer, ForeignKey('rol.id_rol'), nullable=False)
    empleados = relationship("Empleados", back_populates="usuario")
    clientes = relationship("Clientes", back_populates="usuario")
    rol = relationship("Rol", back_populates="usuario")
    
    
    
class Rol(Base):
    __tablename__ = 'rol'
    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    tipo_rol = Column(String(100), nullable=False)
    usuario = relationship("Usuario", back_populates="rol")
    
    
class Inventario(Base):
    __tablename__ = 'inventario'
    id_inventario = Column(Integer, primary_key=True, autoincrement=True)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'), nullable=False)
    cantminima = Column(Float, nullable=False)
    cantmaxima = Column(Float, nullable=False)
    producto = relationship("Productos",back_populates="inventario")

class Detalle_productoInv(Base):
    __tablename__ = 'detalle_productoinv'
    id_detalle = Column(Integer, primary_key=True, autoincrement=True)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'), nullable=False)
    cantidad_actual = Column(Float, nullable=False)
    producto = relationship("Productos",back_populates="detalle_productoinv")
    
    
class Productos(Base):
    __tablename__ = 'productos'
    id_producto = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=True)
    precio = Column(Float, nullable=False)
    talla = Column(String(50), nullable=True)
    modelo = Column(String(20), nullable=False)
    detalle_productoinv = relationship("Detalle_productoInv", back_populates="producto")
    productos_materiaprima = relationship("MateriaPrima", back_populates="productos")
    detalle_producto = relationship("Detalle_Producto", back_populates="producto")
    productos_materiaprima = relationship("MateriaPrima", back_populates="producto")
    inventario = relationship("Inventario", back_populates="producto")
    
class DetalleVent(Base):
    __tablename__ = 'detalle_venta'
    id_detventa = Column(Integer, primary_key=True, autoincrement=True)
    subtotal = Column(Integer, nullable=False)
    iva = Column(Integer, nullable=False)
    ventas = relationship("Ventas", back_populates="deventa")
    detalle_productos = relationship("Detalle_Producto", back_populates="detalle_venta")  # <-- NUEVA RELACIÓN

class Estado(Base):
    __tablename__ = 'estado'
    id_estado = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    nombre = Column(String(100), nullable=False)
    municipio = relationship("Municipio", back_populates="estado")  
    
    
class Municipio(Base):
    __tablename__ = 'municipio'
    id_municipio = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100))
    id_estado = Column(Integer, ForeignKey('estado.id_estado'),nullable=False)
    estado = relationship("Estado", back_populates="municipio")
    provedores = relationship("Provedores", back_populates="municipio")
    sucursal = relationship("Sucursal", back_populates="municipio")
    clientes = relationship("Clientes", back_populates="municipio")
    empleados = relationship("Empleados", back_populates="municipio")
    
class Ventas(Base):
    __tablename__ = 'ventas'
    id_venta = Column(Integer, primary_key=True, autoincrement=True)
    total = Column(Float, nullable=False)
    cantidad = Column(Integer, nullable=False)
    fecha = Column(Date)
    hora = Column(Time)
    id_detventa = Column(Integer, ForeignKey('detalle_venta.id_detventa'))
    deventa = relationship("DetalleVent", back_populates="ventas")
    
    
class Sucursal(Base):
    __tablename__ = 'sucursal'
    id_sucursal = Column(Integer, primary_key=True ,autoincrement=True)
    nombre = Column(String(100), nullable=False)
    num_sucursal = Column(Integer, nullable=False)
    direccion = Column(Text)
    telefono = Column(Integer)
    id_empleado = Column(Integer,ForeignKey('empleados.id_empleado'))
    id_municipio = Column(Integer,ForeignKey('municipio.id_municipio'))
    municipio = relationship("Municipio", back_populates="sucursal")
    
class Clientes(Base):
    __tablename__ = 'clientes'
    id_cliente = Column(Integer,primary_key=True, autoincrement=True)
    nombre = Column(String(50),nullable=False)
    ap = Column(String(50), nullable=False)
    am = Column(String(50), nullable=False)
    telefono = Column(Integer)
    edad = Column(Integer, nullable=False)
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'))
    municipio = relationship("Municipio", back_populates="clientes")
    usuario = relationship("Usuario", back_populates="clientes")
    
class Empleados(Base):
    __tablename__ = 'empleados'
    id_empleado =Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50),nullable=False)
    ap = Column(String(50), nullable=False)
    am = Column(String(50), nullable=False)
    puesto = Column(String(20), nullable=False)
    direccion = Column(Text)
    id_municipio = Column(Integer, ForeignKey('municipio.id_municipio'))
    municipio = relationship("Municipio", back_populates="empleados")
    usuario = relationship("Usuario", back_populates="empleados")
    
if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    print("tablas creadas correctamente en la base de datos")