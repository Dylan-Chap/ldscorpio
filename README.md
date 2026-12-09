# LDScorpio

Proposer une plateforme qui regroupe mes réseaux et qui donne accès à des tutos de jeux que j'aborde en live sur Twitch, axé sur le côté médiéval. Ce site s'adresse aux personnes intéressées par l'histoire et par un gameplay de gestion complet et complexe.

Site en ligne : https://ldscorpio.onrender.com/

## Fonctionnalités

- Accès au bandeau des cookies avec la possibilité d'accepter ou non, avec un vrai effet sur le site.
- Accès au live en direct sur Twitch.
- Accès à Instagram, TikTok et Discord.
- Accès à la boutique partenaire Instant Gaming.
- Accès au planning des lives Twitch.
- Accès au carrousel pour le choix des vidéos tutos.
- Accès aux différentes vidéos tutos hébergées sur YouTube.
- Accès au formulaire Tally pour pouvoir me poser des questions.
- Envoi de la question par Make à mon adresse mail, sans la conserver sur Make.
- Accès au bouton qui permet de remonter la page.
- Accès aux mentions légales, avec un lien pour la page YouTube de l'auteur des vidéos provisoirs : Arensky.
- Accès à la page de politique de confidentialité.
- Affichage adapté aux téléphones (site responsive).

## Technologies

### Langages

- Python : Logique côté serveur avec Flask.
- JavaScript : Interactivité (carrousel, bouton retour en haut, gestion des cookies, lecteur Twitch).
- HTML : Structure des pages.
- CSS : Mise en forme et affichage responsive.

### Framework

- Flask : Gestion des routes et du serveur web.
- Jinja2 : Moteur de templates (héritage avec base.html pour éviter de répéter le code).

### Outils

- Git : Gestion des versions et des branches.
- GitHub : Hébergement du code en ligne et lien avec Render.
- Git Bash : Terminal pour les commandes Git et Shell sous Windows.
- Venv : Environnement virtuel pour isoler les dépendances du projet.
- Pytest : Tests automatisés des routes du site.
- Pre-commit : Vérifications automatiques avant chaque commit.
    - black : Mise en forme automatique du code Python.
    - flake8 : Détection des erreurs et du non-respect des règles de style.
- VS Code : Éditeur de code.

### Services

- Render : Hébergement du site en ligne, avec déploiement automatique à chaque push sur main.
- Tally : Formulaire de contact intégré au site (iframe).
- Make : Automatisation qui envoie chaque réponse du formulaire Tally par e-mail.
- Twitch : Lecteur du live intégré (chargé après acceptation des cookies).
- Youtube : Vidéos tutoriels intégrées (chargées après acceptation des cookies).

## Installation

### Prérequis

- Python 3
- Git

### Étapes

1. Cloner le projet :
```bash
git clone https://github.com/Dylan-Chap/ldscorpio.git
cd ldscorpio
```

2. Créer et activer l'environnement virtuel :
```bash
python -m venv venv
source venv/Scripts/activate
```
(Sur Mac ou Linux : `source venv/bin/activate`)

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

4. Lancer le site :
```bash
python app.py
```

5. Ouvrir le site dans le navigateur : http://127.0.0.1:5000

## Tests

Les tests sont écrits avec pytest dans le fichier `test_app.py`.

Chaque page du site répond correctement (code 200) :
- `/` : page d'accueil
- `/ck3_tutorial` : page des tutos Crusader Kings 3
- `/legal_notice` : mentions légales
- `/privacy` : politique de confidentialité

Autres vérifications :
- `/non_existent_page` : une page qui n'existe pas renvoie bien une erreur 404
- `/` : le texte de présentation s'affiche sur la page d'accueil
- `/static/css/style.css` : le fichier CSS est bien servi par Flask
- `/static/js/cookies.js` : le script des cookies est bien servi par Flask

Pour lancer les tests :
```bash
pytest
```

## Structure

- `app.py` : application Flask principale (définit les routes et lance le serveur)
- `templates/` : pages HTML assemblées par Jinja2 avant d'être envoyées
  - `base.html` : modèle commun (header, footer, cookies)
  - `index.html`, `ck3_tutorial.html`, `legal_notice.html`, `privacy.html` : les pages du site
- `static/` : fichiers statiques envoyés tels quels au navigateur
  - `css/` : feuille de style
  - `font/` : polices MedievalSharp et Lato
  - `img/` : images et icônes
  - `js/` : scripts (carrousel, cookies, retour en haut, année)
- `test_app.py` : tests automatisés des pages avec pytest
- `requirements.txt` : liste des bibliothèques à installer
- `.pre-commit-config.yaml` : configuration des vérifications avant chaque commit
- `.gitignore` : fichiers que Git ne doit pas suivre (venv, cache…)

## Auteur

**LDScorpio** : projet réalisé dans le cadre de la formation Développeur Web et Web Mobile (DWWM) à l'école Beauvoir.

Contact : ldscorpio.contact@gmail.com
