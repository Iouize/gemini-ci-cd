FROM python:3.11-slim

WORKDIR /app

# Copier les fichiers de dépendances
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY app.py .

# Exposer le port
EXPOSE 5000

# Variable d'environnement (sera surchargée par le docker run)
ENV FLASK_APP=app.py

# Commande de démarrage
CMD ["python", "app.py"]
