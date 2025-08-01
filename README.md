# Verificador de Triángulos

Un programa simple en Python que determina el tipo de triángulo basándose en las longitudes de sus tres lados.

## Descripción

Este programa solicita al usuario las longitudes de los tres lados de un triángulo y determina:
- Si los valores forman un triángulo válido
- El tipo de triángulo (equilátero, isósceles o escaleno)

## Funcionalidad

El programa clasifica los triángulos en:
- Equilátero: Los tres lados son iguales
- Isósceles: Dos lados son iguales
- Escaleno: Los tres lados son diferentes

También verifica que los valores ingresados cumplan con la desigualdad triangular (la suma de dos lados debe ser mayor que el tercer lado).

## Requisitos

- Python 3.x

## Cómo ejecutar el programa

### Desde la línea de comandos:

1. Asegúrate de tener Python instalado en tu sistema
2. Guarda el código en un archivo con extensión `.py` (por ejemplo, `triangulos.py`)
3. Abre una terminal o símbolo del sistema
4. Navega hasta el directorio donde guardaste el archivo
5. Ejecuta el programa con el comando:
   ```bash
   python triangulos.py
   ```
   O en algunos sistemas:
   ```bash
   python3 triangulos.py
   ```

### Desde un IDE:

1. Abre tu IDE favorito (PyCharm, Visual Studio Code, IDLE, etc.)
2. Copia y pega el código en un nuevo archivo
3. Guarda el archivo con extensión `.py`
4. Ejecuta el programa usando la opción "Run" de tu IDE

## Ejemplo de uso

```
INGRESE EL LADO A DEL TRIANGULO:
5
INGRESE EL LADO B DEL TRIANGULO:
5
INGRESE EL LADO C DEL TRIANGULO:
5
EL TRIANGULO ES EQUILATERO
```

```
INGRESE EL LADO A DEL TRIANGULO:
3
INGRESE EL LADO B DEL TRIANGULO:
4
INGRESE EL LADO C DEL TRIANGULO:
5
EL TRIANGULO ES ESCALENO
```

```
INGRESE EL LADO A DEL TRIANGULO:
1
INGRESE EL LADO B DEL TRIANGULO:
1
INGRESE EL LADO C DEL TRIANGULO:
5
LOS VALORES INGRESADOS NO FORMAN UN TRIANGULO
```



- El programa acepta valores decimales
- Los valores deben ser números positivos
- Si ingresas valores que no forman un triángulo válido, el programa te lo indicará