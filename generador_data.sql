USE `b9fct6zz84gl6ddfqy0t`;

-- -----------------------------------------------------
-- 1. Inserts para la tabla `paises` (10 registros)
-- -----------------------------------------------------
INSERT INTO `b9fct6zz84gl6ddfqy0t`.`paises` (`idpaises`, `nombre`, `dominio`) VALUES
(1, 'Colombia', 'CO'),
(2, 'Argentina', 'AR'),
(3, 'Brasil', 'BR'),
(4, 'Chile', 'CL'),
(5, 'Ecuador', 'EC'),
(6, 'México', 'MX'),
(7, 'Perú', 'PE'),
(8, 'España', 'ES'),
(9, 'Estados Unidos', 'US'),
(10, 'Panamá', 'PA');

-- -----------------------------------------------------
-- 2. Inserts para la tabla `clientes` (10 registros)
-- -----------------------------------------------------
INSERT INTO `b9fct6zz84gl6ddfqy0t`.`clientes` (`idclientes`, `nombre`, `apellido`, `telefono`, `email`, `direccion`, `cp`, `ciudad`, `pais`) VALUES
(1, 'Carlos', 'Gómez', '3001234567', 'carlos.gomez@email.com', 'Calle 10 # 5-20', '150001', 'Tunja', 1),
(2, 'María', 'Rodríguez', '3109876543', 'maria.rodriguez@email.com', 'Carrera 7 # 45-12', '110111', 'Bogotá', 1),
(3, 'Andrés', 'Martínez', '3204567890', 'andres.martinez@email.com', 'Avenida Poblado # 12-30', '050021', 'Medellín', 1),
(4, 'Laura', 'Hernández', '3157891234', 'laura.hernandez@email.com', 'Calle 5 # 38-15', '760001', 'Cali', 1),
(5, 'Juan', 'Pérez', '3012345678', 'juan.perez@email.com', 'Carrera 54 # 72-80', '080001', 'Barranquilla', 1),
(6, 'Sofía', 'López', '3118765432', 'sofia.lopez@email.com', 'Avenida San Martín # 4-10', '130001', 'Cartagena', 1),
(7, 'Diego', 'Sánchez', '3123456789', 'diego.sanchez@email.com', 'Carrera 27 # 34-50', '680001', 'Bucaramanga', 1),
(8, 'Valentina', 'Ramírez', '3165432198', 'valentina.ramirez@email.com', 'Calle 20 # 8-40', '660001', 'Pereira', 1),
(9, 'Camila', 'Torres', '3189871234', 'camila.torres@email.com', 'Avenida Santander # 60-15', '170001', 'Manizales', 1),
(10, 'Mateo', 'Díaz', '3045678912', 'mateo.diaz@email.com', 'Calle 15 # 12-05', '152210', 'Duitama', 1);

-- -----------------------------------------------------
-- 3. Inserts para la tabla `productos` (10 registros)
-- -----------------------------------------------------
INSERT INTO `b9fct6zz84gl6ddfqy0t`.`productos` (`idproductos`, `nombre`, `descripcion`, `foto`, `precio`, `cantidad`) VALUES
(1, 'Laptop Pro 15', 'Portátil 16GB RAM 512GB SSD', 'https://ejemplo.com/img/laptop.jpg', 3500000, 15),
(2, 'Mouse Inalámbrico', 'Mouse ergonómico óptico USB', 'https://ejemplo.com/img/mouse.jpg', 85000, 50),
(3, 'Teclado Mecánico', 'Teclado retroiluminado RGB', 'https://ejemplo.com/img/teclado.jpg', 240000, 30),
(4, 'Monitor 24 Pulgadas', 'Monitor Full HD IPS 75Hz', 'https://ejemplo.com/img/monitor.jpg', 680000, 20),
(5, 'Audífonos Bluetooth', 'Cancelación de ruido activa', 'https://ejemplo.com/img/audifonos.jpg', 320000, 40),
(6, 'Disco SSD 1TB', 'Unidad de estado sólido NVMe', 'https://ejemplo.com/img/ssd.jpg', 390000, 25),
(7, 'Memoria USB 64GB', 'Flash drive USB 3.2', 'https://ejemplo.com/img/usb.jpg', 45000, 100),
(8, 'Cámara Web HD', 'Webcam 1080p con micrófono', 'https://ejemplo.com/img/webcam.jpg', 150000, 35),
(9, 'Silla Ergonómica', 'Silla de oficina ajustable', 'https://ejemplo.com/img/silla.jpg', 750000, 12),
(10, 'Base Refrigerante', 'Soporte con doble ventilador', 'https://ejemplo.com/img/base.jpg', 95000, 45);

-- -----------------------------------------------------
-- 4. Inserts para la tabla `ventas` (10 registros)
-- -----------------------------------------------------
INSERT INTO `b9fct6zz84gl6ddfqy0t`.`ventas` (`idventas`, `idclientes`, `fecha`, `monto`) VALUES
(1, 1, '2026-11-01', 3585000),
(2, 2, '2026-11-03', 920000),
(3, 3, '2026-11-05', 320000),
(4, 4, '2026-11-07', 780000),
(5, 5, '2026-11-10', 135000),
(6, 6, '2026-11-12', 750000),
(7, 7, '2026-11-14', 300000),
(8, 8, '2026-11-16', 190000),
(9, 9, '2026-11-18', 3500000),
(10, 10, '2026-11-20', 410000);

-- -----------------------------------------------------
-- 5. Inserts para la tabla `articulos_x_venta` (10 registros)
-- -----------------------------------------------------
INSERT INTO `b9fct6zz84gl6ddfqy0t`.`articulos_x_venta` (`idarticulos_venta`, `idventas`, `idproductos`, `cantidad`) VALUES
(1, 1, 1, 1),
(2, 1, 2, 1),
(3, 2, 3, 1),
(4, 2, 4, 1),
(5, 3, 5, 1),
(6, 4, 6, 2),
(7, 5, 7, 3),
(8, 6, 9, 1),
(9, 7, 8, 2),
(10, 8, 10, 2);