# Pruebas de IF4101

Las pruebas están en [test_ejercicios.py](./test_ejercicios.py). Abre PowerShell en la raíz del repositorio, donde está el archivo pyproject.toml.

## Ejecutar todas las pruebas

```powershell
uv run python -m unittest discover -s tests -v
```

## Ejecutar solo el saludo personalizado

```powershell
uv run python -m unittest discover -s tests -v -k test_003
```

## Resultados esperados

| Ejercicio | Entrada | Salida por líneas |
| --- | --- | --- |
| 001 · Su primera suma | Ninguna | 10, luego 80 |
| 002 · Una variable que cambia | Ninguna | 88, luego 100 |
| 003 · Saludo personalizado | Isaac | Hola, Isaac. Bienvenido a IF4101 |

## Agregar otra prueba

Dentro de la clase TestEjercicios, crea un método cuyo nombre empiece por `test_`. Usa `comprobar_salida` con el nombre de la carpeta, el paquete dentro de src y una lista de textos con una entrada por línea esperada.

Si el programa pide datos con `input()`, usa `patch` para simular la entrada. Este es el ejemplo del ejercicio 003.

```python
def test_003_saludo_personalizado(self):
    with patch("builtins.input", return_value="Isaac"):
        self.comprobar_salida(
            "003-Saludo-personalizado",
            "003_saludo_personalizado",
            ["Hola, Isaac. Bienvenido a IF4101"],
        )
```

Para varias entradas, usa `side_effect=["8", "2"]` en lugar de `return_value`. Cada llamada a `input()` recibe el siguiente texto de la lista.

## Interpretar el resultado

- **OK** indica que las pruebas ejecutadas pasaron. Revisa cuántas se ejecutaron.
- **FAIL** indica que la salida difiere de la esperada. Revisa espacios, puntuación y orden.
- **ERROR** indica una excepción. Lee la última línea del mensaje y revisa el archivo indicado.
- **NO TESTS RAN** indica que no se encontraron pruebas. Comprueba la carpeta actual y el nombre del método.
