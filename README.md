# Cálculo de Esfuerzos Normales

## Descripción
Este proyecto contiene un algoritmo desarrollado en Python que permite calcular los esfuerzos normales en secciones estructurales sometidas a momentos flectores.

El programa **únicamente aplica para tres casos específicos**:
- Perfil tipo L
- Perfil tipo I
- Sección circular hueca

A partir de las dimensiones ingresadas por el usuario, el sistema calcula:
- Centroide
- Momentos de inercia (Ix, Iy)
- Esfuerzos normales en puntos clave de la sección

---

## Funcionamiento
El programa solicita al usuario datos geométricos en metros y, mediante un menú interactivo, permite seleccionar el tipo de sección a analizar.

Posteriormente, realiza los cálculos y muestra:
- Distancias respecto al centroide
- Esfuerzo normal en cada punto
- Tipo de esfuerzo (Tensión o Compresión)

---

## Casos incluidos

###  Caso A: Perfil L
Se analiza una sección en forma de L considerando un área compuesta.

### Caso B: Perfil I
Se evalúa una viga tipo I dividida en tres partes (alas y alma).

### Caso C: Circular Hueco
Se calcula el comportamiento de una sección anular (tubo).

## Integrantes
- Dominguez Hernandez Moises
- Huber Jiménez Joel
- Jimenez Velazquez Victor manuel
- Magaña Leyva Dante Antonio
- Perez Flores Augusto Antonio
- Ricardez Santos Roberto

## Uso
Ejecutar el archivo en Python y seleccionar el caso deseado desde el menú.
