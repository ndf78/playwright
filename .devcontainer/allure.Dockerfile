# Utiliser une image de base officielle de Nodejs
FROM timbru31/java-node:8-jre-20

# Définir variable
ENV UID="1000"
ENV GID="1000"

# Définir le répertoire de travail dans le conteneur
WORKDIR /workspace

# Copier le code de l'application
COPY ./.devcontainer/scripts ./scripts

# Donner les droits d'ecriture à l'utilisateur créee
RUN chown -R ${UID}:${GID} /workspace

# Utilisateur par défaut
USER ${UID}:${GID}

RUN yarn add allure-commandline

CMD ["bash", "./scripts/generateRapport.sh"]
