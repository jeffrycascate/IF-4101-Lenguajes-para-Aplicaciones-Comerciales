# IF4101 · Lenguajes para aplicaciones comerciales

Guía de práctica para la primera clase de Python del 4 de enero de 2027, Universidad de Costa Rica, Sede de Occidente.

## Cómo empezar

1. Abre la carpeta del proyecto en VS Code con **Archivo → Abrir carpeta**.
2. Abre la terminal integrada en la raíz del proyecto. Ejecuta `uv --version` y después `uv run python --version`. El segundo comando prepara el entorno local `.venv` si hace falta. El proyecto admite Python 3.10 o posterior.
3. En la paleta de comandos (Ctrl+Shift+P), elige **Python: Select Interpreter** y selecciona `.venv\Scripts\python.exe`.
4. Lee `001-Su-primera-suma/enunciado.txt`. Crea `main.py` en esa carpeta, escribe tu solución y guarda con Ctrl+S.
5. Desde la raíz del proyecto, ejecuta el archivo en PowerShell.

```powershell
uv run python .\001-Su-primera-suma\main.py
```

Para el siguiente ejercicio cambia la ruta. Si ya estás dentro de la carpeta del ejercicio, usa `uv run python main.py`. Cuando el programa solicite datos, escribe un valor y pulsa Enter antes de introducir el siguiente.

## Pruebas unitarias con uv

Las pruebas están en [test_ejercicios.py](./tests/test_ejercicios.py). Abre PowerShell en la raíz del repositorio, donde está el archivo pyproject.toml.

### Ejecutar todas las pruebas

```powershell
uv run python -m unittest discover -s tests -v
```

### Ejecutar solo el saludo personalizado

```powershell
uv run python -m unittest discover -s tests -v -k test_003
```

### Resultados esperados

| Ejercicio | Entrada | Salida por líneas |
| --- | --- | --- |
| 001 · Su primera suma | Ninguna | 10, luego 80 |
| 002 · Una variable que cambia | Ninguna | 88, luego 100 |
| 003 · Saludo personalizado | Isaac | Hola, Isaac. Bienvenido a IF4101 |

### Agregar otra prueba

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

### Interpretar el resultado

- **OK** indica que las pruebas ejecutadas pasaron. Revisa cuántas se ejecutaron.
- **FAIL** indica que la salida difiere de la esperada. Revisa espacios, puntuación y orden.
- **ERROR** indica una excepción. Lee la última línea del mensaje y revisa el archivo indicado.
- **NO TESTS RAN** indica que no se encontraron pruebas. Comprueba la carpeta actual y el nombre del método.

## Capítulo 2 · Variables, tipos y operadores

Una variable es un nombre que apunta a un valor. Usa nombres descriptivos como `precio_unitario`. El signo `=` asigna un valor y `==` compara dos valores.

| Tipo | Ejemplo | Uso |
| --- | --- | --- |
| int | `edad = 25` | Enteros |
| float | `precio = 1250.75` | Decimales con punto |
| str | `nombre = "Ana"` | Texto entre comillas |
| bool | `activo = True` | Verdadero o falso |

```python
precio = 1250.75
cantidad = 2
subtotal = precio * cantidad
print(type(cantidad), type(subtotal))
print(f"Subtotal: {subtotal:.2f}")
```

La cantidad es un entero y el subtotal es un decimal. El formato `:.2f` muestra dos cifras decimales. El resultado es 2501.50.

| Operadores | Qué hacen | Ejemplo |
| --- | --- | --- |
| +, -, *, / | Sumar, restar, multiplicar, dividir | `10 / 3` da aproximadamente 3.33 |
| //, % | Cociente entero y residuo | `10 // 3` da 3 y `10 % 3` da 1 |
| ** | Potencia | `2 ** 3` da 8 |
| ==, !=, <, <=, >, >= | Comparar valores | `10 >= 10` da True |
| and, or, not | Combinar o negar condiciones | `True and False` da False |
| +=, -= | Actualizar una variable | `cantidad += 1` suma una unidad |

### Práctica 1 · Variables y tipos

Haz 001, 002 y 003 en ese orden. Después abre 019 y prueba a cambiar `cantidad = 2` por `cantidad = "2"`. Comprueba ambos tipos con `type()`. Explica por qué `"2" + "3"` produce el texto 23 y `2 + 3` produce el entero 5.

### Práctica 2 · Operadores y entrada de datos

Esta práctica guiada reúne los ejercicios 007 y 008 del proyecto, que corresponden a los ejercicios 3 y 4 de la Práctica 1 del manual. Revisa primero 020 y 021. Recuerda que `input()` devuelve texto. Convierte la entrada con `int()` para enteros o `float()` para decimales.

1. En 007, calcula el precio con un 13 % de impuesto. Prueba con 1000 y comprueba que el total es 1130.
2. En 008, pide dos números y muestra las cuatro operaciones básicas. Con 8 y 2 espera 10, 6, 16 y 4.
3. Como reto, calcula el cociente entero y el residuo de 17 entre 5. Comprueba que el cociente es 3 y el residuo es 2.

## Qué estudiar primero

- **001 a 003** · Lee «De la consola al archivo .py», «Su primera conversación con Python», «Operadores», «Variables y tipos de datos» y «Convertir tipos y armar texto».
- **007 y 008** · Practica `input()` y la conversión a `float`. Usa un punto para escribir decimales.
- **010 y 011** · Practica `if`, `elif`, `else` y `match`. Usa cuatro espacios para indentar los bloques.
- **013 y 014** · Practica `for`, `range()` y `while`. Revisa cuándo termina cada bucle.
- **016** · Integra entrada, decisiones, bucles y cálculos en la caja registradora.
- **Retos** · Practica funciones, valores de retorno y validación. Para probar una función, llámala con datos de ejemplo y muestra el resultado fuera de la función.
- **018 a 024** · Son demostraciones. Consulta el ejemplo inicial en cada sección y reproduce el cambio indicado.
- **025** · Práctica adicional de descuentos.

La numeración del proyecto sigue las actividades de la presentación. La Práctica 1 del manual tiene su propia numeración. La clase recomienda los ejercicios 1 a 14 del manual para la ruta base y 34 a 36 para la ruta reto. Consulta el manual para los enunciados que no aparecen en las diapositivas.

## Ejemplo adicional de while

El bucle se repite mientras la condición sea verdadera. Aquí el contador cambia en cada vuelta, así que el programa imprime 1, 2 y 3 y termina al llegar a 4.

```python
contador = 1
while contador <= 3:
    print(contador)
    contador += 1
```

## Índice

Marca cada casilla con `[x]` después de comprobar los resultados.

- [ ] [001-Su-primera-suma](./001-Su-primera-suma/enunciado.txt) · Ruta base
- [ ] [002-Una-variable-que-cambia](./002-Una-variable-que-cambia/enunciado.txt) · Ruta base
- [ ] [003-Saludo-personalizado](./003-Saludo-personalizado/enunciado.txt) · Ruta base
- [ ] [004-Factura-con-IVA](./004-Factura-con-IVA/enunciado.txt) · Ruta reto
- [ ] [005-Version-compatible](./005-Version-compatible/enunciado.txt) · Ruta reto
- [ ] [006-Simulador-del-PATH](./006-Simulador-del-PATH/enunciado.txt) · Ruta reto
- [ ] [007-Precio-con-impuesto](./007-Precio-con-impuesto/enunciado.txt) · Ruta base · Práctica 1, ejercicio 3
- [ ] [008-Cuatro-operaciones](./008-Cuatro-operaciones/enunciado.txt) · Ruta base · Práctica 1, ejercicio 4
- [ ] [009-Desglose-de-billetes](./009-Desglose-de-billetes/enunciado.txt) · Ruta reto
- [ ] [010-Positivo-negativo-o-cero](./010-Positivo-negativo-o-cero/enunciado.txt) · Ruta base · Práctica 1, ejercicio 13
- [ ] [011-Es-dia-laboral](./011-Es-dia-laboral/enunciado.txt) · Ruta base · Práctica 1, ejercicio 8
- [ ] [012-Factura-del-hotel](./012-Factura-del-hotel/enunciado.txt) · Ruta reto · Práctica 1, ejercicio 33
- [ ] [013-Cuadrados-y-cubos](./013-Cuadrados-y-cubos/enunciado.txt) · Ruta base · Práctica 1, ejercicio 39
- [ ] [014-Promedio-hasta-que-diga-basta](./014-Promedio-hasta-que-diga-basta/enunciado.txt) · Ruta base · Práctica 1, ejercicio 28
- [ ] [015-Numeros-primos](./015-Numeros-primos/enunciado.txt) · Ruta reto · Práctica 1, ejercicio 26
- [ ] [016-La-caja-registradora](./016-La-caja-registradora/enunciado.txt) · Ruta base
- [ ] [017-El-cajero-automatico](./017-El-cajero-automatico/enunciado.txt) · Ruta reto · Práctica 1, ejercicio 37
- [ ] [018-Mi-primer-script](./018-Mi-primer-script/enunciado.txt) · Demostración
- [ ] [019-Preguntele-a-Python-el-tipo](./019-Preguntele-a-Python-el-tipo/enunciado.txt) · Demostración
- [ ] [020-Datos-de-una-persona](./020-Datos-de-una-persona/enunciado.txt) · Demostración
- [ ] [021-Pruebe-los-operadores](./021-Pruebe-los-operadores/enunciado.txt) · Demostración
- [ ] [022-Aprobo-el-curso](./022-Aprobo-el-curso/enunciado.txt) · Demostración
- [ ] [023-Un-menu-con-match](./023-Un-menu-con-match/enunciado.txt) · Demostración
- [ ] [024-Contar-aprobados-y-aplazados](./024-Contar-aprobados-y-aplazados/enunciado.txt) · Demostración
- [ ] [025-Venta-con-descuento](./025-Venta-con-descuento/enunciado.txt) · Práctica adicional

## Cómo revisar tu trabajo

Lee la última línea del error y localiza la línea indicada en tu archivo. Si aparece NameError, revisa el nombre de la variable. Si aparece ValueError al convertir una entrada, comprueba el formato del número. Si el resultado es incorrecto, imprime temporalmente los valores intermedios y compáralos con tu cálculo a mano.

## 001 · Su primera suma

**Ruta base** · [Abrir enunciado](./001-Su-primera-suma/enunciado.txt)

Imprima el resultado de 5 + 5 y luego el de 88 - 8, cada uno en su línea.

**Prueba de control**

5 + 5 produce 10 y 88 - 8 produce 80. Verifica que aparecen en dos líneas.

<details>
<summary>Ver pista</summary>

Use print() dos veces: una para cada operación.

</details>

## 002 · Una variable que cambia

**Ruta base** · [Abrir enunciado](./002-Una-variable-que-cambia/enunciado.txt)

Cree la variable suma con el valor 88 e imprímala. Luego súmele 12, guarde el resultado en la misma variable y vuelva a imprimirla.

**Prueba de control**

La primera línea debe mostrar 88 y la segunda 100. Cambia el valor inicial a 10 y comprueba que ahora termina en 22.

<details>
<summary>Ver pista</summary>

Puede escribir suma = suma + 12 (o suma += 12).

</details>

## 003 · Saludo personalizado

**Ruta base** · [Abrir enunciado](./003-Saludo-personalizado/enunciado.txt)

Guarde su nombre en la variable nombre e imprima exactamente: Hola, <su nombre>. Bienvenido a IF4101 (o Bienvenida).

**Prueba de control**

Con Isaac, comprueba que aparece exactamente `Hola, Isaac. Bienvenido a IF4101`. Cambia el nombre y verifica que el saludo se actualiza.

<details>
<summary>Ver pista</summary>

Una forma: print(f"Hola, {nombre}. Bienvenido a IF4101")

</details>

## 004 · Factura con IVA

**Ruta reto** · [Abrir enunciado](./004-Factura-con-IVA/enunciado.txt)

Defina total_con_iva(items, iva=0.13). Cada ítem es una tupla (nombre, cantidad, precio en colones). Retorne el total con IVA redondeado a 2 decimales. Luego imprima una factura alineada con f-strings, una línea por producto y el total al final.

**Prueba de control**

Dos teclados de ₡12.500 y un ratón de ₡5.000 suman ₡30.000. Con IVA el total es ₡33.900. Con una lista vacía debe ser cero.

<details>
<summary>Ver pista</summary>

sum(c * p for _, c, p in items) le da el subtotal. Para alinear: f"{nombre:<10}{monto:>12,.2f}". Piense en la lista vacía.

</details>

## 005 · ¿Versión compatible?

**Ruta reto** · [Abrir enunciado](./005-Version-compatible/enunciado.txt)

Escriba version_ok(v, minima="3.10"). Recibe un texto como la salida de python --version (por ejemplo "Python 3.12.1") y retorna True si la versión es igual o mayor que la mínima. Cuidado: como texto, "3.9" > "3.10".

**Prueba de control**

Prueba Python 3.9.9, Python 3.10 y Python 3.12.1 con el mínimo predeterminado. Espera False, True y True.

<details>
<summary>Ver pista</summary>

Convierta "3.12.1" en la tupla (3, 12, 1): Python compara tuplas elemento por elemento.

</details>

## 006 · Simulador del PATH

**Ruta reto** · [Abrir enunciado](./006-Simulador-del-PATH/enunciado.txt)

Windows recorre las carpetas del PATH en orden hasta encontrar el programa. Escriba buscar(programa, path, disco): path es un texto separado por ; y disco un diccionario carpeta → lista de archivos. Retorne la ruta completa del primer archivo encontrado o None.

**Prueba de control**

Con dos carpetas A y B que contienen el mismo archivo, prueba el orden A;B y luego B;A. Debe ganar la primera. Busca un archivo ausente y espera None.

<details>
<summary>Ver pista</summary>

Ignore las entradas vacías (";;" o un ";" final) y use disco.get(carpeta, []). Una la ruta con "\\".

</details>

## 007 · Precio con impuesto

**Ruta base · Práctica 1, ejercicio 3** · [Abrir enunciado](./007-Precio-con-impuesto/enunciado.txt)

Pida el precio de un producto e imprima el total a pagar con el 13% de impuesto de venta.

**Entrada de ejemplo**

```text
1000
```

**Prueba de control**

Para 28.000 espera un billete de cada denominación 20.000, 5.000, 2.000 y 1.000. Para 1.500 espera ValueError.

<details>
<summary>Ver pista</summary>

Sumar el 13% es multiplicar por 1.13: total = precio * 1.13

</details>

## 008 · Cuatro operaciones

**Ruta base · Práctica 1, ejercicio 4** · [Abrir enunciado](./008-Cuatro-operaciones/enunciado.txt)

Pida dos números y muestre, en este orden, la suma, la resta, la multiplicación y la división.

**Entrada de ejemplo**

```text
8
2
```

**Prueba de control**

Con 1.000 espera 1.130. Con cero espera cero. Comprueba que el impuesto se suma al precio original.

<details>
<summary>Ver pista</summary>

b = float(input("Segundo número: ")) y luego un print por operación, por ejemplo print("Suma:", a + b)

</details>

## 009 · Desglose de billetes

**Ruta reto** · [Abrir enunciado](./009-Desglose-de-billetes/enunciado.txt)

Escriba desglose(monto): retorna un diccionario billete → cantidad con la menor cantidad de billetes (20000, 10000, 5000, 2000 y 1000), sin incluir los que no se usan. Si el monto no se puede pagar exacto, lance ValueError.

**Prueba de control**

Con 8 y 2 espera 10, 6, 16 y 4. Invierte los valores para comprobar el orden de la resta y la división. Usa un divisor distinto de cero.

<details>
<summary>Ver pista</summary>

divmod(monto, billete) devuelve juntos el cociente y lo que sobra. Si al final sobra algo, raise ValueError("...").

</details>

## 010 · Positivo, negativo o cero

**Ruta base · Práctica 1, ejercicio 13** · [Abrir enunciado](./010-Positivo-negativo-o-cero/enunciado.txt)

Pida un número e imprima positivo, negativo o cero.

**Entrada de ejemplo**

```text
-3
```

**Prueba de control**

Con -3, 0 y 2.5 espera negativo, cero y positivo respectivamente.

<details>
<summary>Ver pista</summary>

Use elif numero < 0: para el segundo caso y else: para el tercero.

</details>

## 011 · ¿Es día laboral?

**Ruta base · Práctica 1, ejercicio 8** · [Abrir enunciado](./011-Es-dia-laboral/enunciado.txt)

Pida un día del 1 (lunes) al 7 (domingo). Imprima Laboral, No laboral (sábado y domingo) o Día no válido. Use match.

**Entrada de ejemplo**

```text
6
```

**Prueba de control**

Prueba 1 y 5 para Laboral, 6 y 7 para No laboral, 0 y 8 para Día no válido.

<details>
<summary>Ver pista</summary>

Puede escribir case 1 | 2 | 3 | 4 | 5: y terminar con case _: para lo que no sea válido.

</details>

## 012 · Factura del hotel

**Ruta reto · Práctica 1, ejercicio 33** · [Abrir enunciado](./012-Factura-del-hotel/enunciado.txt)

Escriba factura_hotel(noches, adultos, ninos, desc_adulto=0, desc_nino=0). Cada persona paga 20 000 colones por noche; los descuentos son porcentajes de 0 a 100. Retorne el total con 13% de impuesto, o None si un descuento no es válido.

**Prueba de control**

Una noche para un adulto sin descuento cuesta ₡22.600. Tres noches, dos adultos y tres niños con descuentos del 5 % y 10 % respectivamente dan ₡311.880. Un descuento del 101 % debe devolver None.

<details>
<summary>Ver pista</summary>

Valide primero y retorne temprano: if not (0 <= desc_adulto <= 100 and 0 <= desc_nino <= 100): return None

</details>

## 013 · Cuadrados y cubos

**Ruta base · Práctica 1, ejercicio 39** · [Abrir enunciado](./013-Cuadrados-y-cubos/enunciado.txt)

Pida un número entero y muestre el cuadrado y el cubo de los 5 números que le siguen. Si escribe 3, empieza en 4: 16 y 64.

**Entrada de ejemplo**

```text
3
```

**Prueba de control**

Con 3 debes procesar 4, 5, 6, 7 y 8. La primera pareja es 16 y 64, la última 64 y 512.

<details>
<summary>Ver pista</summary>

El fin de range no se incluye: para llegar hasta n + 5 hay que escribir n + 6. Falta imprimir también k ** 3.

</details>

## 014 · Promedio hasta que diga basta

**Ruta base · Práctica 1, ejercicio 28** · [Abrir enunciado](./014-Promedio-hasta-que-diga-basta/enunciado.txt)

Pida números positivos y termine cuando llegue un cero o un negativo, que no se cuenta. Imprima el promedio.

**Entrada de ejemplo**

```text
10
20
30
-1
```

**Prueba de control**

Con 10, 20, 30 y -1 espera 20. Con 5 y 0 espera 5. Si el primer valor es cero, evita dividir entre cero.

<details>
<summary>Ver pista</summary>

Dentro del bucle: suma += n y cantidad += 1. Al final, divida solo si cantidad > 0.

</details>

## 015 · Números primos

**Ruta reto · Práctica 1, ejercicio 26** · [Abrir enunciado](./015-Numeros-primos/enunciado.txt)

Escriba primos(n): retorna la lista de primos desde 2 hasta n, incluido. Luego imprima los del 1 al 100.

**Prueba de control**

Con 1 espera una lista vacía. Con 11 espera [2, 3, 5, 7, 11]. Hasta 100 hay 25 primos y el último es 97.

<details>
<summary>Ver pista</summary>

Basta probar divisores hasta la raíz cuadrada: mientras d * d <= k. Otra opción es la criba de Eratóstenes.

</details>

## 016 · La caja registradora

**Ruta base** · [Abrir enunciado](./016-La-caja-registradora/enunciado.txt)

Pida precios hasta que se escriba 0. Si el subtotal es de 50 000 o más, aplique 10% de descuento. Después sume el 13% de impuesto. Imprima, en este orden: cantidad de productos, subtotal y total.

**Entrada de ejemplo**

```text
30000
40000
0
```

**Prueba de control**

Con 30.000, 40.000 y 0 espera 2 productos, subtotal de ₡70.000 y total de ₡71.190. Con 50.000 y 0 espera ₡50.850.

<details>
<summary>Ver pista</summary>

total = subtotal; if subtotal >= 50000: total = subtotal * 0.9; y al final total = total * 1.13. Imprima subtotal sin descuento.

</details>

## 017 · El cajero automático

**Ruta reto · Práctica 1, ejercicio 37** · [Abrir enunciado](./017-El-cajero-automatico/enunciado.txt)

Escriba procesar(saldo, opcion, monto=0), sin print ni input. Las opciones son "ver", "depositar" y "retirar". Retorna (saldo_nuevo, mensaje). Mensajes de error: Fondos insuficientes, Monto inválido (cero o negativo) y Opción inválida; en esos casos el saldo no cambia. Después agréguele el menú en VS Code.

**Prueba de control**

Desde ₡10.000 deposita ₡2.000 y retira ₡3.000. Deben quedar ₡9.000. Prueba retirar ₡10.000, depositar cero y elegir una opción desconocida. Comprueba cada mensaje y que el saldo sigue en ₡9.000.

<details>
<summary>Ver pista</summary>

Use guardas: case "retirar" if monto > saldo:. El orden de los case importa.

</details>

## 018 · Mi primer script

**Demostración** · [Abrir enunciado](./018-Mi-primer-script/enunciado.txt)

Cambie los textos y vuelva a ejecutar.

**Ejemplo inicial de la clase**

```python
# Esto es un comentario: Python lo ignora
"""
Esto es un comentario
de varias líneas
"""
print("Curso de Python")
print("IF4101", "III ciclo", 2026)
print("a", "b", "c", sep=" - ")
```

Usa # para comentar una línea. El argumento sep indica qué aparece entre los valores de print().

**Prueba de control**

Cambia el texto del saludo y guarda antes de ejecutar. Comprueba que aparece el texto nuevo.

## 019 · Pregúntele a Python el tipo

**Demostración** · [Abrir enunciado](./019-Preguntele-a-Python-el-tipo/enunciado.txt)

Agregue una variable bool y muestre su tipo.

**Ejemplo inicial de la clase**

```python
producto = "Teclado"
cantidad = 2
precio = 12500.50

print(producto, type(producto))
print(cantidad, type(cantidad))
print(precio, type(precio))

cantidad = "dos"   # ahora es texto
print(cantidad, type(cantidad))
```

El texto es str, la cantidad es int y el precio es float. Al asignar "dos", cantidad pasa a ser str. Agrega disponible = True y comprueba que su tipo es bool.

**Prueba de control**

Prueba con True y comprueba que el tipo es bool. Compara con el tipo de la cantidad y el precio.

## 020 · Datos de una persona

**Demostración** · [Abrir enunciado](./020-Datos-de-una-persona/enunciado.txt)

Quite el int() y lea el error.

**Entrada de ejemplo**

```text
Ana
25
```

**Ejemplo inicial de la clase**

```python
nombre = input("Nombre: ")
edad = int(input("Edad: "))

print("Hola,", nombre)
print(f"El otro año cumple {edad + 1}")
```

input() devuelve texto. int() convierte la edad a entero para poder sumarle 1. La f-string evalúa la expresión entre llaves.

**Prueba de control**

Con Ana y 25 observa qué pasa al quitar la conversión de edad. Recupera la conversión y vuelve a probar.

## 021 · Pruebe los operadores

**Demostración** · [Abrir enunciado](./021-Pruebe-los-operadores/enunciado.txt)

¿Qué cambia si quita los paréntesis?

**Ejemplo inicial de la clase**

```python
a = 10
b = 3
print(a // b, a % b)
print((a + b) * 2)
print(a > b and b > 5)
print("¿Es par?", a % 2 == 0)
```

// calcula el cociente entero y % el residuo. Con 10 y 3 obtienes 3 y 1. La última comparación comprueba si 10 es par.

**Prueba de control**

Compara (10 + 3) * 2 con 10 + 3 * 2. Los resultados son 26 y 16.

## 022 · ¿Aprobó el curso?

**Demostración** · [Abrir enunciado](./022-Aprobo-el-curso/enunciado.txt)

Agregue un elif: de 60 a 69, "Va a ampliación".

**Entrada de ejemplo**

```text
68
```

**Ejemplo inicial de la clase**

```python
nota = float(input("Nota final: "))

if nota >= 70:
    print("Aprobado")
else:
    print("Aplazado")

if nota < 0 or nota > 100:
    print("Revise: la nota debe estar entre 0 y 100")
```

Con 70 se ejecuta el primer bloque. Con 68 se ejecuta else. La segunda condición revisa el rango por separado.

**Prueba de control**

Prueba los límites 59, 60, 69 y 70. Solo 60 y 69 deben mostrar el mensaje de ampliación.

## 023 · Un menú con match

**Demostración** · [Abrir enunciado](./023-Un-menu-con-match/enunciado.txt)

Agregue la opción 4: Reportes.

**Entrada de ejemplo**

```text
2
```

**Ejemplo inicial de la clase**

```python
opcion = int(input("1 Vender, 2 Devolver, 3 Salir: "))

match opcion:
    case 1:
        print("Registrando la venta…")
    case 2:
        print("Registrando la devolución…")
    case 3:
        print("Hasta luego")
    case _:
        print("Opción no válida")
```

Cada case corresponde a una opción. El caso _ recibe cualquier valor que no coincida con los anteriores.

**Prueba de control**

Comprueba que 4 muestra Reportes y que las opciones anteriores siguen funcionando.

## 024 · Contar aprobados y aplazados

**Demostración** · [Abrir enunciado](./024-Contar-aprobados-y-aplazados/enunciado.txt)

La primera entrada es la cantidad de estudiantes. Agregue el promedio del grupo.

**Entrada de ejemplo**

```text
3
85
60
70
```

**Ejemplo inicial de la clase**

```python
cantidad = int(input("¿Cuántos estudiantes? "))
aprobados = 0
aplazados = 0

for i in range(1, cantidad + 1):
    nota = int(input(f"Nota del estudiante {i}: "))
    if nota >= 70:
        aprobados += 1
    else:
        aplazados += 1

print(f"Aprobados: {aprobados}")
print(f"Aplazados: {aplazados}")
```

range empieza en 1 y excluye el límite superior. Cada nota incrementa un solo contador. Con 85, 60 y 70 obtienes dos aprobados y un aplazado.

**Prueba de control**

Con tres notas 85, 60 y 70, espera dos aprobados, un aplazado y un promedio cercano a 71,67.

## 025 · Venta con descuento

**Práctica adicional** · [Abrir enunciado](./025-Venta-con-descuento/enunciado.txt)

Pide el precio unitario y la cantidad. Calcula el subtotal. Si alcanza ₡10.000, aplica un descuento del 10 %. Muestra subtotal, descuento y total.

**Prueba de control**

Con precio 2.500 y cantidad 3 espera subtotal 7.500, descuento 0 y total 7.500. Con cantidad 4 espera subtotal 10.000, descuento 1.000 y total 9.000.

<details>
<summary>Ver pista</summary>

Calcula primero el subtotal y decide el descuento antes de restarlo.

</details>

