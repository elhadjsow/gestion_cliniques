# Gestion Clinique

Ce projet est une application web de gestion de clinique développée avec Django et SQLite.

## Fonctionnalités principales
- Gestion des patients, rendez-vous, consultations, factures
- Gestion des rôles : administrateur, médecin, secrétaire, pharmacien, patient
- Gestion de la pharmacie et des stocks
- Tableau de bord centralisé
- Paiement en ligne via l'API Paytech

## Démarrage rapide
1. Installez les dépendances :
   ```bash
   pip install django
   ```
2. Appliquez les migrations :
   ```bash
   python manage.py migrate
   ```
3. Lancez le serveur :
   ```bash
   python manage.py runserver
   ```

## À faire
- Créer les applications Django pour chaque module métier
- Concevoir les modèles selon le cahier des charges
- Développer une interface utilisateur moderne et responsive
- Intégrer l'API Paytech pour les paiements

---
Projet initié le 1 août 2025.
