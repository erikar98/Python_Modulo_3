# Sistema de Gestión de Tienda de Videojuegos

## Autores:
Erika Yessenia Restrepo Sandoval.
Kevin Alejandro Lancheros Arevalo.

Proyecto desarrollado como ejercicio integrador de Python en el Módulo 3.

## Descripción

Este proyecto es un sistema desarrollado en Python para administrar el inventario y las ventas de una tienda de videojuegos.

El programa permite:

- Agregar videojuegos
- Mostrar inventario
- Buscar videojuegos
- Actualizar precios
- Registrar ventas
- Mostrar estadísticas
- Eliminar videojuegos
- Consultar historial de ventas

El sistema fue desarrollado utilizando Programación Orientada a Objetos (POO).

---

# Tecnologías utilizadas

- Python 3

---

# Conceptos aplicados

Este proyecto implementa:

- Clases y objetos
- Encapsulamiento
- Métodos
- Diccionarios
- Listas
- Condicionales
- Ciclos `while` y `for`
- Validación de datos
- Programación Orientada a Objetos

---

# Estructura del proyecto

## Clase `Videojuego`

Representa un videojuego individual.

### Responsabilidades

- Gestionar precio
- Gestionar stock
- Realizar ventas
- Mostrar información

### Atributos

- código
- nombre
- plataforma
- precio
- cantidad
- vendidos

---

## Clase `TiendaVideojuegos`

Administra toda la tienda.

### Responsabilidades

- Gestionar inventario
- Registrar ventas
- Mostrar estadísticas
- Buscar videojuegos
- Eliminar videojuegos
- Mostrar historial de ventas

---

# Funcionalidades

## 1. Agregar videojuego

Permite registrar nuevos videojuegos validando:

- código único
- precio válido
- cantidad válida

---

## 2. Mostrar inventario

Muestra todos los videojuegos registrados.

---

## 3. Buscar videojuego por código

Busca un videojuego específico usando su código.

---

## 4. Actualizar precio

Permite modificar el precio de un videojuego.

---

## 5. Registrar venta

Permite vender videojuegos validando:

- existencia del juego
- stock disponible

También aplica:

- descuento del 10% en ventas mayores a $500.000

---

## 6. Mostrar estadísticas

Muestra:

- total videojuegos
- valor total inventario
- promedio de precios
- videojuego más costoso
- videojuego con mayor stock
- videojuego más vendido

---
## 7. Eliminar Videojuego

Elimina el videojuego por código.

---

## 8. Buscar Videojuegos por el nombre de la plataforma

Muestra videojuegos que pertenecen a la misma plataforma, no hay que escribir la palabra exacta de la plataforma sino una palabra "clave". Entonces:

| Usuario escribe | Encuentra       |
| --------------- | --------------- |
| play            | PlayStation 5   |
| xbox            | Xbox Series X   |
| xbox            | Xbox Series S   |
| series          | Xbox Series X   |
| series          | Xbox Series S   |
| switch          | Nintendo Switch |
| nintendo        | Nintendo Switch |


---

## 9. Inventario bajo

Muestra todos los videojuegos con menos de 3 unidades.

---

## 10. Historial de ventas

Muestra todas las ventas realizadas.

---

## 11. Finalizar Programa

Finaliza la ejecucion del programa.

---

# Ejecución del programa

Ejecutar:

```bash
python tiendaDeVideoJuegos.py
```

---

# Menú principal

```text
1. Agregar videojuego
2. Mostrar inventario
3. Buscar videojuego por código
4. Actualizar precio
5. Registrar venta
6. Mostrar estadísticas
7. Eliminar videojuego
8. Buscar videojuego por plataforma
9. Mostrar inventario bajo
10. Mostrar historial ventas
11. Salir
```

---

