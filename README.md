# Taller Mecánico

Proyecto hecho en Django para la evaluación, que representa un **taller mecánico**.  
Se trabajó con tres aplicaciones: **Mecánico, Vehículo y Procedimiento**.

# Requisitos
- Python 3.x  
- pip  
- (opcional) entorno virtual para aislar dependencias  

# Instalación
1. Clonar o descargar el proyecto.  
2. Crear y activar entorno virtual (opcional):  
   python -m venv venv
   source venv/bin/activate   # En Windows usar venv\Scripts\activate

3. Instalar Django:  
   pip install Django

4. Ejecutar migraciones:  
   python manage.py migrate

# Ejecución
Para iniciar el servidor de desarrollo:  
   python manage.py runserver

Luego abrir en el navegador: http://127.0.0.1:8000/admin/  

- Usuario: nora  
- Clave: nora12345  

Con estas credenciales se puede acceder al panel de administración y gestionar los datos de **Mecánicos**, **Vehículos** y **Procedimientos**.

#
