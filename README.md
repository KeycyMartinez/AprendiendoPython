# AprendiendoPython


## 🐍 Iniciando en variables

Este bloque de código introduce conceptos básicos de Python como variables, tipos de datos, operaciones, estructuras y métodos. Vamos paso a paso:

### 🔢 Variables numéricas y operaciones

```python
num1 = 2
num2 = 5
suma = num1 + num2
print(str(suma+3)+"Piolin")
```

- `num1` y `num2` son variables tipo entero (`int`).
- `suma` guarda el resultado de sumar `num1` y `num2`, o sea `7`.
- Luego se imprime `str(suma+3)+"Piolin"`, que convierte `10` en texto y lo concatena con `"Piolin"`, dando como resultado:  
  **`10Piolin`**

### 🔤 Reasignación de variables

```python
num1 = "Piolin"
print(num1)
```

- Ahora `num1` se convierte en una cadena (`str`) con el valor `"Piolin"`.
- Se imprime directamente:  
  **`Piolin`**

### 📦 Tuplas y listas

```python
tupla1 = (1, "Piolin", True)
L = [2, "Koko", False]
print(tupla1)
print(L)
```

- `tupla1` es una **tupla**: estructura inmutable que puede contener distintos tipos de datos.
- `L` es una **lista**: estructura mutable que también puede mezclar tipos.
- Se imprimen ambas:
  - Tupla: `(1, 'Piolin', True)`
  - Lista: `[2, 'Koko', False]`

### 🚫 Inmutabilidad de tuplas

```python
#tupla1.__add__(3) las tuplas son inmutables
```

- Este comentario indica que no se puede modificar una tupla directamente. El intento de usar `.add()` no es válido.

### ➕ Modificando listas

```python
L.append(3)
L.insert(2, "Koko2")
print(L)
```

- `.append(3)` agrega el número `3` al final de la lista.
- `.insert(2, "Koko2")` inserta `"Koko2"` en la posición 2.
- Resultado final de `L`:  
  **`[2, 'Koko', 'Koko2', False, 3]`**

### 🧠 Objetos y métodos

```python
#num1.count() Los tipos primitivos son objetos también
```

- Aunque `num1` es ahora una cadena, el comentario señala que incluso los tipos primitivos como `str`, `int`, etc., son **objetos** en Python y tienen métodos como `.count()`.

---

