USE factura2024;
GO

-- Insertar en Estado
INSERT INTO Estado (Id_Estado, Nombre_Estado) VALUES
(1, 'Jalisco'),
(2, 'Colima'),
(3, 'Nayarit'),
(4, 'Michoacán'),
(5, 'Guerrero'),
(6, 'Zacatecas');

-- Insertar en Clientes
INSERT INTO Clientes (Id_Cte, Id_Estado, Nombre_Cte, Ciudad_Cte, CP_Cte, RFC_Cte) VALUES
(101, 1, 'Luis Pérez', 'Guadalajara', '44100', 'LPE010101AA1'),
(102, 2, 'Ana López', 'Colima', '28000', 'ALO020202BB2'),
(103, 3, 'Carlos Ruiz', 'Tepic', '63000', 'CRU030303CC3'),
(104, 4, 'Diana Vargas', 'Morelia', '58000', 'DVA040404DD4'),
(105, 5, 'Ernesto Soto', 'Acapulco', '39300', 'ESO050505EE5'),
(106, 6, 'Fernanda Mora', 'Zacatecas', '98000', 'FMO060606FF6');

-- Insertar en Productos
INSERT INTO Productos (Id_producto, Desc_producto, Precio_unit) VALUES
(1, 'Teclado inalámbrico', 350.00),
(2, 'Mouse óptico', 150.00),
(3, 'Monitor LED 24"', 2800.00),
(4, 'Laptop 14" Intel i5', 13500.00),
(5, 'Impresora multifuncional', 2200.00),
(6, 'Memoria USB 64GB', 180.00);

-- Insertar en Cte_Pedido
INSERT INTO Cte_Pedido (Id_Cte, Id_pedido, Fecha_pedido) VALUES
(101, 5001, '2024-05-01'),
(102, 5002, '2024-05-02'),
(103, 5003, '2024-05-03'),
(104, 5004, '2024-05-04'),
(105, 5005, '2024-05-05'),
(106, 5006, '2024-05-06');

-- Insertar en Detalle_Pedido
INSERT INTO Detalle_Pedido (Id_pedido, Id_producto, Cantidad) VALUES
(5001, 1, 2),
(5001, 2, 1),
(5002, 3, 1),
(5003, 6, 5),
(5004, 4, 1),
(5005, 5, 2),
(5006, 1, 1),
(5006, 2, 1),
(5006, 6, 2),
(5002, 6, 3),
(5003, 1, 1),
(5005, 2, 2);
