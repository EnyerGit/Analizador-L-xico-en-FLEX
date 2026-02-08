# Analizador Léxico de Expresiones Matemáticas

Proyecto de análisis léxico desarrollado con Flex y Python.

## Descripción

Este analizador léxico identifica y clasifica tokens en expresiones matemáticas. Es la primera fase de un compilador que divide el código fuente en unidades básicas llamadas tokens.

## Tokens Reconocidos

El analizador identifica los siguientes tipos de tokens:

| Token | Descripción | Ejemplo |
|-------|-------------|---------|
| `NUMERO` | Números enteros | 123, 45, 0 |
| `DECIMAL` | Números con punto decimal | 3.14, 0.5, 10.25 |
| `SUMA` | Operador suma | + |
| `RESTA` | Operador resta | - |
| `MULTIPLICACION` | Operador multiplicación | * |
| `DIVISION` | Operador división | / |
| `PARENTESIS_IZQ` | Paréntesis izquierdo | ( |
| `PARENTESIS_DER` | Paréntesis derecho | ) |

## Tecnologías Utilizadas

- Flex 2.6+ - Generador de analizadores léxicos
- GCC - Compilador de C
- Python 3.13 - Lenguaje para la interfaz gráfica
- Tkinter - Biblioteca de interfaces gráficas

## Requisitos

Para compilar y ejecutar este proyecto necesitas:

- Python 3.13+ instalado
- Flex instalado
- GCC instalado
- MSYS2 (en Windows)

### Instalación en Windows con MSYS2:
```bash
pacman -S flex gcc
```

## Instalación y Uso

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU-USUARIO/analizador-lexico.git
cd analizador-lexico
```

### 2. Ejecutar la aplicación
```bash
python interfaz.py
```

La primera vez que ejecutes la aplicación, te preguntará si deseas compilar el analizador. Presiona "Sí" y espera unos segundos.

### 3. Usar el analizador

1. Escribe una expresión matemática en el área de texto
2. Presiona el botón "Analizar"
3. Los tokens identificados aparecerán en el área de resultados

## Ejemplos de Uso

### Ejemplo 1: Suma simple
```
Entrada: 3 + 5

Salida:
NUMERO: 3
SUMA: +
NUMERO: 5

--- Total de tokens: 3 ---
```

### Ejemplo 2: Expresión con paréntesis
```
Entrada: (10 + 5) * 3

Salida:
PARENTESIS_IZQ: (
NUMERO: 10
SUMA: +
NUMERO: 5
PARENTESIS_DER: )
MULTIPLICACION: *
NUMERO: 3

--- Total de tokens: 7 ---
```

### Ejemplo 3: Números decimales
```
Entrada: 3.14 * 2.5

Salida:
DECIMAL: 3.14
MULTIPLICACION: *
DECIMAL: 2.5

--- Total de tokens: 3 ---
```

### Ejemplo 4: Error léxico
```
Entrada: 3 + x

Salida:
NUMERO: 3
SUMA: +
ERROR: Caracter no reconocido 'x'

--- Total de tokens: 2 ---
```

## Estructura del Proyecto
```
analizador-lexico/
├── analizador.l          # Especificación Flex (reglas léxicas)
├── interfaz.py           # Interfaz gráfica en Python
├── README.md             # Este archivo
├── .gitignore            # Archivos a ignorar en Git
├── analizador.exe        # Ejecutable (generado tras compilar)
└── lex.yy.c             # Código C generado por Flex (temporal)
```

## Cómo Funciona

### Análisis Léxico

El archivo `analizador.l` define las reglas de reconocimiento usando expresiones regulares:

- `[0-9]+` → Reconoce números enteros (uno o más dígitos)
- `[0-9]+\.[0-9]+` → Reconoce números decimales
- `"+"`, `"-"`, `"*"`, `"/"` → Reconocen operadores
- `"("`, `")"` → Reconocen paréntesis
- `[ \t\n]` → Ignora espacios en blanco

### Autómata Finito

El analizador funciona como un autómata finito determinista (AFD):
```
INICIO → Lee caracter → Identifica patrón → Emite token → Vuelve a INICIO
```

Ejemplo de transiciones:
```
Estado INICIO
  ├─ Si lee dígito (0-9) → Estado NÚMERO
  ├─ Si lee operador (+,-,*,/) → Emite TOKEN_OPERADOR
  ├─ Si lee paréntesis → Emite TOKEN_PARENTESIS
  └─ Si lee espacio → IGNORA

Estado NÚMERO
  ├─ Si lee dígito → Sigue en NÚMERO
  ├─ Si lee punto (.) → Estado DECIMAL
  └─ Si lee otro caracter → Emite TOKEN_NUMERO, vuelve a INICIO

Estado DECIMAL
  ├─ Si lee dígito → Sigue en DECIMAL
  └─ Si lee otro caracter → Emite TOKEN_DECIMAL, vuelve a INICIO
```

### Proceso de Compilación

1. Flex lee `analizador.l` y genera `lex.yy.c` (código C con el autómata)
2. GCC compila `lex.yy.c` y genera `analizador.exe`
3. Python ejecuta `analizador.exe` y muestra los resultados en la interfaz gráfica

## Conceptos Teóricos

### ¿Qué es un Analizador Léxico?

Es la primera fase de un compilador. Sus funciones son:

- Leer el código fuente caracter por caracter
- Agrupar caracteres en unidades significativas (tokens)
- Eliminar espacios en blanco y comentarios
- Detectar errores léxicos
- Facilitar el trabajo del analizador sintáctico

### ¿Qué es un Token?

Un token es la unidad mínima con significado en un lenguaje. Es como una "palabra" del lenguaje de programación.

Ejemplo:
- En español: "El gato come" → 3 palabras
- En código: "3 + 5" → 3 tokens (NUMERO, SUMA, NUMERO)

## Solución de Problemas

### Error: "No se encontró analizador.exe"
Solución: Compila el proyecto usando el botón en la interfaz gráfica o manualmente con:
```bash
flex analizador.l
gcc lex.yy.c -o analizador.exe
```

### Error: "flex: command not found"
Solución: Instala Flex:
```bash
pacman -S flex    # En MSYS2
```

### Error: "No module named tkinter"
Solución: Tkinter viene incluido con Python. Reinstala Python desde [python.org](https://www.python.org/downloads/)

## Autor

Proyecto desarrollado como tarea de compiladores

## Licencia

Este proyecto es de código abierto con fines educativos

## Referencias

- [Flex Documentation](https://github.com/westes/flex)
- [Lexical Analysis - Wikipedia](https://en.wikipedia.org/wiki/Lexical_analysis)

- [Python Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
