
# Actividad M7 L4: Gestión de Migraciones en Django

1. Comprensión teórica

# ¿Qué es una migración en Django?
Una migración es un archivo de Python generado automáticamente por Django que actúa como un "sistema de control de versiones" para el esquema de la base de datos. Cada archivo de migración contiene las instrucciones necesarias para crear, modificar o eliminar tablas y columnas en la base de datos, manteniéndola sincronizada con el código del proyecto.

# ¿Qué problema soluciona respecto a los cambios en los modelos?
Soluciona el problema de la alteración manual de la base de datos. En lugar de escribir sentencias SQL complejas (`ALTER TABLE`, `ADD COLUMN`, etc.) directamente en el motor de base de datos de producción (corriendo el riesgo de cometer errores o perder datos), Django automatiza este proceso de forma segura, replicable y consistente en cualquier entorno (desarrollo, prueba o producción).

# ¿Por qué no basta con modificar el archivo `models.py` directamente sin hacer migraciones?
Porque `models.py` es solo una representación a nivel de código Python de cómo queremos que se vean los datos. El motor de base de datos (PostgreSQL, SQLite, MySQL, etc.) no lee el archivo `models.py`. Si modificamos el archivo pero no generamos ni aplicamos las migraciones, la base de datos real seguirá teniendo la estructura antigua, lo que provocará errores de ejecución como `OperationalError: no such column...` cuando Django intente interactuar con campos que no existen físicamente en la BD.

---

2. Crear y aplicar migraciones

Para este ejercicio, utilizaremos la app `principal` y modificaremos el modelo `Libro` agregando el campo `isbn`.

a) Modificación del modelo en `models.py`
Se agregó el nuevo campo `isbn` permitiendo valores nulos o vacíos temporalmente para evitar conflictos con registros existentes:

```python
# principal/models.py
from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    # Nuevo campo agregado para la actividad:
    isbn = models.CharField(max_length=13, blank=True, null=True)

    def __str__(self):
        return self.titulo 

b) Ejecución y explicación de comandos: 

Ejecutamos los siguientes comandos en la terminal de nuestro proyecto:
python manage.py makemigrations principal

¿Qué hace?: Inspecciona los cambios realizados en el archivo models.py de la app principal (en este caso, la adición de isbn) y genera un nuevo archivo de migración empaquetado en Python (por ejemplo, 0002_libro_isbn.py) dentro de la carpeta migrations/. No altera la base de datos aún.

python manage.py migrate principal:

¿Qué hace?: Toma el archivo de migración recién generado (y cualquier otro pendiente) y ejecuta las sentencias SQL correspondientes dentro del motor de base de datos. En este paso es cuando la columna isbn se crea físicamente en la tabla de la base de datos.


c) Verificación del nuevo campo: 
Para comprobar que el campo isbn este disponible y funcional, accedemos al Django Shell:

python manage.py shell
Dentro del shell, ejecutamos el siguiente código de prueba:

Python
from principal.models import Libro

# Crear un registro de prueba con el nuevo campo
nuevo_libro = Libro.objects.create(titulo="Django Avanzado", autor="Anónimo", isbn="9781234567890")

# Consultar el registro y verificar su ISBN
libro_guardado = Libro.objects.get(isbn="9781234567890")
print(f"Libro: {libro_guardado.titulo} - ISBN: {libro_guardado.isbn}")
# Salida esperada: Libro: Django Avanzado - ISBN: 9781234567890
3. Aplicar migraciones existentes (Ejercicio Pedagógico)
Pasos realizados:
Se eliminó manualmente el archivo generado en el paso anterior (ej. 0002_libro_isbn.py).

Se volvió a ejecutar python manage.py makemigrations (lo que volvió a recrear el archivo).

Se aplicó nuevamente con python manage.py migrate.

¿Qué sucede si no aplicas una migración pendiente?
Si dejas una migración pendiente (es decir, creaste el archivo con makemigrations pero no ejecutaste migrate), el sistema entrará en un estado de desincronización.

Al intentar guardar o consultar datos que involucren al campo isbn, Django enviará una consulta a la base de datos buscando la columna isbn. Como la base de datos no ha sido actualizada (porque faltó el migrate), el motor de base de datos arrojará un error crítico (OperationalError: no such column o similar) y la aplicación web se caerá por completo para los usuarios.

4. Revisión de estado
Ejecutamos el comando general de control:

cmd
python manage.py showmigrations
Información que entrega y cómo leer los resultados:
Este comando nos muestra un listado ordenado de todas las aplicaciones del proyecto junto con todas sus migraciones históricas.

Para saber qué migraciones ya se aplicaron y cuáles están pendientes, nos fijamos en los corchetes [ ] al lado izquierdo de cada archivo:

[X] (Con una X): Significa que la migración ya fue aplicada con éxito en la base de datos actual.

[ ] (Vacío): Significa que la migración fue creada en el código pero está pendiente de ser aplicada (requiere ejecutar python manage.py migrate).

Ejemplo visual del resultado:

Plaintext
admin
 [X] 0001_initial
 [X] 0002_logentry_remove_auto_add 
principal
 [X] 0001_initial
 [X] 0002_libro_isbn 
