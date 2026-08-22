# AI_Project
AI_Project
# Sistema de Recomendaciones de Películas con GitHub Copilot

## Descripción

Este proyecto implementa un **sistema de recomendaciones de películas** que usa GitHub Copilot para generar código Python. El programa recomienda películas basándose en el género que busca el usuario y el rating mínimo que prefiere.

## ¿Cómo funciona?

El código:
1. Almacena 10 películas con información (género, año, rating)
2. Busca películas que coincidan con el género solicitado
3. Filtra por rating mínimo
4. Ordena las recomendaciones por rating (mejor primero)
5. Muestra el resultado al usuario

## Tecnología

- **Lenguaje**: Python 3
- **Herramienta**: GitHub Copilot (para generar el código)
- **Librerías**: Solo JSON (librería estándar)

## Películas en la Base de Datos

| ID | Película | Género | Año | Rating |
|----|----------|--------|-----|--------|
| 1 | The Matrix | Sci-Fi | 1999 | 8.7 |
| 2 | Inception | Sci-Fi | 2010 | 8.8 |
| 3 | The Dark Knight | Action | 2008 | 9.0 |
| 4 | Interstellar | Sci-Fi | 2014 | 8.6 |
| 5 | Pulp Fiction | Crime | 1994 | 8.9 |
| 6 | Forrest Gump | Drama | 1994 | 8.8 |
| 7 | The Godfather | Crime | 1972 | 9.2 |
| 8 | Tenet | Sci-Fi | 2020 | 7.3 |
| 9 | Top Gun | Action | 1986 | 7.2 |
| 10 | Oppenheimer | Drama | 2023 | 8.5 |

## Cómo ejecutar

### Paso 1: Guardar el código
Guarda el archivo `recommendation_system.py` en tu computadora.

### Paso 2: Abrir terminal
Abre la terminal en la carpeta donde guardaste el archivo.

### Paso 3: Ejecutar
```bash
python recommendation_system.py
```

## Resultado esperado

Cuando ejecutes el programa, verá:

```
╔══════════════════════════════════════════════════════════╗
║           SISTEMA DE RECOMENDACIONES DE PELÍCULAS        ║
╚══════════════════════════════════════════════════════════╝

============================================================
PELÍCULAS DISPONIBLES
============================================================
1. The Matrix              | Sci-Fi     | 1999 | ⭐ 8.7
2. Inception               | Sci-Fi     | 2010 | ⭐ 8.8
3. The Dark Knight         | Action     | 2008 | ⭐ 9.0
...
============================================================

BÚSQUEDA 1: Películas de Ciencia Ficción con rating > 8.0
------------------------------------------------------------
✓ Inception (2010) - Rating: 8.8
✓ The Matrix (1999) - Rating: 8.7
✓ Interstellar (2014) - Rating: 8.6

BÚSQUEDA 2: Películas de Crimen con rating > 8.5
------------------------------------------------------------
✓ The Godfather (1972) - Rating: 9.2
✓ Pulp Fiction (1994) - Rating: 8.9

BÚSQUEDA 3: Películas de Acción con rating > 7.0
------------------------------------------------------------
✓ The Dark Knight (2008) - Rating: 9.0
✓ Top Gun (1986) - Rating: 7.2
```

## Estructura del código

### 1. Base de datos (líneas 5-15)
Diccionario con 10 películas. Cada una tiene: título, género, año y rating.

```python
movies = {
    1: {"title": "The Matrix", "genre": "Sci-Fi", "year": 1999, "rating": 8.7},
    ...
}
```

### 2. Función de recomendación (líneas 17-44)
Busca películas que coincidan con los criterios:
- Género específico
- Rating mínimo

```python
def get_recommendations(user_genre, min_rating=7.0):
    # Busca películas por género y rating
    # Retorna lista ordenada por rating (mejor primero)
```

### 3. Función para mostrar películas (líneas 46-54)
Imprime todas las películas disponibles en una tabla.

```python
def show_all_movies():
    # Muestra lista de todas las películas
```

### 4. Función principal (líneas 56-96)
Ejecuta el programa:
- Muestra todas las películas
- Hace 3 búsquedas de ejemplo
- Imprime resultados

```python
def main():
    # Ejecuta el sistema completo
```

## Cómo usar GitHub Copilot para generar este código

Si quieres reproducir este proceso:

### 1. Crear archivo vacío
En VS Code, crea `recommendation_system.py`

### 2. Escribir comentarios
```python
# Sistema de recomendaciones de películas
# Base de datos con 10 películas
# Función para buscar por género y rating
# Función para mostrar todas las películas
# Función principal que ejecuta todo
```

### 3. Dejar que Copilot sugiera
Copilot generará automáticamente:
- Variables y estructuras de datos
- Funciones completas
- Lógica de búsqueda y filtrado

### 4. Revisar y aceptar
- Presiona **Tab** para aceptar sugerencias
- Presiona **Escape** para rechazar
- Edita manualmente si es necesario

## Líneas de código

- **Total**: ~120 líneas
- **Generadas por Copilot**: ~85%
- **Modificadas manualmente**: ~15%

## Tiempo de desarrollo

- Crear comentarios: 2 minutos
- Copilot genera código: 3 minutos
- Revisar y ajustar: 5 minutos
- **Total**: ~10 minutos

## Lo que aprendí

✅ **Copilot entiende bien comentarios claros**
- Cuanto mejor explicas qué quieres, mejor genera

✅ **Acelera el desarrollo significativamente**
- Sin Copilot: 30-40 minutos
- Con Copilot: 10-15 minutos

✅ **No genera código perfecto siempre**
- Tienes que revisar y ajustar
- A veces necesita pequeños cambios

✅ **Es mejor para código estructurado**
- Funciones claras
- Lógica simple
- Datos bien organizados

## Posibles mejoras

1. Agregar más películas a la base de datos
2. Cargar películas desde un archivo JSON externo
3. Agregar más géneros
4. Permitir búsquedas interactivas (pedir input al usuario)
5. Guardar favoritos en un archivo
6. Buscar por año o rango de ratings

## Conclusión

Este proyecto demuestra cómo **GitHub Copilot acelera el desarrollo** sin reemplazar la necesidad de entender el código. Es una herramienta poderosa para:
- Prototipos rápidos
- Código repetitivo
- Funciones estándar

Pero siempre debes revisar, entender y ajustar el código generado.

---

**Actividad**: ETDI02 U3 S14 - Tendencias Emergentes en IA  
**Institución**: INACAP  
**Fecha**: Agosto 2026  
**Herramienta**: GitHub Copilot  
**Lenguaje**: Python 3