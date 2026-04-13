# Usa una versión ligera de Python
FROM python:3.9-slim

# Crea una carpeta dentro del contenedor
WORKDIR /app

# Copia e instala requerimientos
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copia todo tu código
COPY . .

# Comando para encender la app
CMD ["python3", "app.py"]