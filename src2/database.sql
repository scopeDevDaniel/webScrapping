CREATE DATABASE idealista;

\c idealista

CREATE TABLE pisos(titulo TEXT, precio INTEGER NOT NULL, garaje BOOLEAN, url TEXT, planta TEXT, habitaciones INTEGER, metros_cuadrados INTEGER NOT NULL, precio_m2 MONEY, compraAlquiler TEXT DEFAULT 'compra');
