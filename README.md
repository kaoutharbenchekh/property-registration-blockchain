# PropertyChain

**PropertyChain** est une application web développée avec **Python** et **Flask** qui implémente un système de gestion foncière basé sur une **blockchain privée**. Le projet permet l'enregistrement et le transfert de propriétés tout en garantissant l'intégrité et la traçabilité des transactions grâce à la cryptographie RSA et aux signatures numériques.

---

## Fonctionnalités

- Authentification des utilisateurs
- Inscription avec génération automatique de clés RSA
- Connexion sécurisée avec mots de passe chiffrés (bcrypt)
- Enregistrement de nouvelles propriétés
- Transfert de propriété
- Consultation de toutes les propriétés
- Historique des propriétaires
- Blockchain Explorer
- Tableau de bord Web avec Bootstrap
- Vérification de l'intégrité de la blockchain

---

## Technologies utilisées

- Python 3
- Flask
- SQLite
- Bootstrap 5
- HTML5 / CSS3
- Jinja2
- RSA Cryptography
- SHA-256
- bcrypt

---

## Structure du projet

```text
PropertyChain/

│── app.py
│── auth.py
│── database.py
│── user.py
│── wallet.py
│── block.py
│── blockchain.py
│── transaction.py
│── property.py
│── property_registry.py
│── propertychain.db
│── README.md
│── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── welcome.html
│   ├── login.html
│   ├── register.html
│   ├── index.html
│   ├── register_property.html
│   ├── transfer_property.html
│   ├── properties.html
│   ├── property_details.html
│   └── blockchain.html
│
└── static/
    └── css/
        └── style.css
```

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/username/PropertyChain.git
cd PropertyChain
```

### 2. Créer un environnement virtuel (optionnel mais recommandé)

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

Ou installer manuellement :

```bash
pip install flask bcrypt cryptography
```

### 4. Lancer l'application

```bash
python app.py
```

L'application sera disponible à l'adresse :

```
http://127.0.0.1:5000
```

---

## Utilisation

### 1. Créer un compte

Accéder à :

```
/register
```

Renseigner :

- Nom complet
- Adresse e-mail
- Mot de passe
- Rôle

Une paire de clés RSA est automatiquement générée pour chaque utilisateur.

---

### Se connecter

Accéder à :

```
/login
```

Après authentification, l'utilisateur accède au tableau de bord.

---

### Enregistrer une propriété

Depuis le menu :

```
Register Property
```

Renseigner :

- Identifiant
- Titre
- Adresse
- Ville
- Superficie

Une transaction **REGISTER** est créée puis ajoutée à la blockchain.

---

### Transférer une propriété

Depuis :

```
Transfer Property
```

Sélectionner une propriété et renseigner le nouveau propriétaire.

Une transaction **TRANSFER** est créée puis enregistrée dans la blockchain.

---

### Explorer la blockchain

Depuis :

```
Blockchain
```

L'utilisateur peut consulter :

- les blocs ;
- les transactions ;
- les hash ;
- les hash précédents ;
- les nonces.

---

## Sécurité

Le projet implémente plusieurs mécanismes de sécurité :

- Authentification des utilisateurs
- Hachage des mots de passe avec **bcrypt**
- Génération de clés RSA
- Signatures numériques
- Hachage SHA-256
- Vérification de l'intégrité de la blockchain

---

## Base de données

Dans la version actuelle, SQLite est utilisée pour stocker les utilisateurs.

### Table `users`

| Champ | Description |
|--------|-------------|
| id | Identifiant |
| full_name | Nom complet |
| email | Adresse e-mail |
| password | Mot de passe haché |
| role | Rôle |
| public_key | Clé publique RSA |
| private_key | Clé privée RSA |

Les propriétés et la blockchain sont actuellement gérées en mémoire par l'application.

---

## Perspectives d'amélioration

Les évolutions suivantes pourraient être apportées :

- Persistance des propriétés dans SQLite
- Persistance de la blockchain dans une base de données
- Historique des transferts en base de données
- Authentification à deux facteurs (2FA)
- Génération automatique de certificats PDF
- Déploiement sur un serveur Cloud
- Réseau blockchain distribué
- Gestion avancée des rôles et permissions