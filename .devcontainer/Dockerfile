# Utiliser une image de base officielle de Nodejs
FROM mcr.microsoft.com/playwright/python:v1.52.0-noble

# Définir variable
ENV USERNAME=1000
ENV PYTHONPATH=/workspace

# Définir le répertoire de travail dans le conteneur
WORKDIR /workspace

# # Créer un utilisateur pour le dev container
# RUN groupadd --gid 1001 $USERNAME \
#     && useradd --uid 1001 --gid $USERNAME --shell /bin/bash --create-home $USERNAME

# Copier le code de l'application
COPY ./app ./app

# Donner les droits d'ecriture à l'utilisateur créee
# RUN chown -R $USERNAME:$USERNAME /workspace

# Utilisateur par défaut
USER $USERNAME

# Installer les dépendances
RUN pip install --no-cache-dir -r /workspace/app/requirements.txt

# Commande par défaut
CMD ["python", "/workspace/app/src/main.py"]