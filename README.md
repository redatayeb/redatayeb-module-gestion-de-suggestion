# Projet Odoo Docker - Gestion des Suggestions

Ce projet configure un environnement de développement Odoo 17 en utilisant Docker et Docker Compose. Il inclut un module personnalisé "Gestion des Suggestions".

## Description

L'objectif de ce projet est de fournir un environnement prêt à l'emploi pour développer et tester des modules Odoo. Il est actuellement configuré pour exécuter le module `gestion_suggestions`.

### Module : Gestion des Suggestions
Ce module permet aux utilisateurs de soumettre, suivre et gérer des suggestions.

- **Fonctionnalités principales** : Création et suivi de suggestions.
- **Auteur** : Reda
- **Version Odoo** : 17.0

## Prérequis

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

## Installation et Démarrage

1. **Cloner le projet** (si nécessaire) :
   ```bash
   git clone <votre-repot>
   cd Odoo-Docker
   ```

2. **Lancer les conteneurs** :
   Exécutez la commande suivante à la racine du projet pour télécharger les images et démarrer les services :
   ```bash
   docker-compose up -d
   ```

   Pour voir les logs en temps réel :
   ```bash
   docker-compose logs -f
   ```

3. **Accéder à Odoo** :
   Ouvrez votre navigateur et allez à l'adresse : [http://localhost:8088](http://localhost:8088)

   *Note : Le mot de passe Master par défaut est souvent `admin` ou celui défini dans la configuration.*

## Configuration Technique

- **Odoo Image** : `odoo:17.0`
- **Base de données** : `postgres:16`
- **Ports** :
  - Odoo Web : `8088` (mappé sur le 8069 interne)
  - PostgreSQL : `5432`

### Commandes utiles

- **Arrêter les services** :
  ```bash
  docker-compose down
  ```

- **Redémarrer Odoo** (utile après modification du code Python) :
  ```bash
  docker-compose restart odoo17
  ```

## Structure du projet

- `addons/` : Contient les modules Odoo personnalisés (ex: `gestion_suggestions`).
- `config/` : Fichiers de configuration Odoo.
- `docker-compose.yml` : Orchestration des conteneurs Docker.
