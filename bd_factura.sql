-- Crear la base de datos
CREATE DATABASE factura2024;
GO

USE factura2024;
GO

-- Tabla Estado
CREATE TABLE Estado (
    Id_Estado INT PRIMARY KEY,
    Nombre_Estado VARCHAR(100)
);

-- Tabla Clientes
CREATE TABLE Clientes (
    Id_Cte INT PRIMARY KEY,
    Id_Estado INT,
    Nombre_Cte VARCHAR(100),
    Ciudad_Cte VARCHAR(100),
    CP_Cte VARCHAR(10),
    RFC_Cte VARCHAR(20),
    FOREIGN KEY (Id_Estado) REFERENCES Estado(Id_Estado)
);

-- Tabla Productos
CREATE TABLE Productos (
    Id_producto INT PRIMARY KEY,
    Desc_producto VARCHAR(150),
    Precio_unit DECIMAL(10,2)
);

-- Tabla Cte_Pedido
CREATE TABLE Cte_Pedido (
    Id_Cte INT,
    Id_pedido INT PRIMARY KEY,
    Fecha_pedido DATE,
    FOREIGN KEY (Id_Cte) REFERENCES Clientes(Id_Cte)
);

-- Tabla Detalle_Pedido
CREATE TABLE Detalle_Pedido (
    Id_pedido INT,
    Id_producto INT,
    Cantidad INT,
    PRIMARY KEY (Id_pedido, Id_producto),
    FOREIGN KEY (Id_pedido) REFERENCES Cte_Pedido(Id_pedido),
    FOREIGN KEY (Id_producto) REFERENCES Productos(Id_producto)
);
