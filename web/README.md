# Britannia Pub – site web (Django + React)

Même visuel que le site actuel, mais le contenu (photos, affiches, textes,
horaires…) se modifie depuis l'**administration Django**, entièrement en français.

```
web/
├── backend/          Django : API + administration (/admin)
├── frontend/         React (Vite) + serveur Caddy (HTTPS automatique)
├── docker-compose.yml
└── .env.example      configuration à copier en .env
```

## Ce que le patron peut faire dans l'admin (`https://britannia-pub.ch/admin`)

| Menu | Contenu |
|---|---|
| **Paramètres du site** | logo, titre, texte et photo de l'Underbrit, adresse, téléphone, e-mail, horaires, carte Google Maps, liens Facebook / Instagram, titres de la page événements. **Chaque section et chaque information a une case « Afficher … »** pour la montrer ou la cacher. |
| **Photos de l'accueil** | ajouter / supprimer / réordonner les photos de la grille, case « Afficher sur le site » pour masquer une photo sans la supprimer. |
| **Événements** | affiches « Événements annuels » et « Événements à venir ». Option « Masquer automatiquement une fois passé » : l'affiche disparaît le lendemain de sa date. |

Les photos envoyées depuis un téléphone sont automatiquement tournées dans le bon
sens, réduites à 2000 px et compressées (le site reste rapide).

---

## Mise en ligne avec Coolify (recommandé si Coolify est installé sur le serveur)

1. Dans Coolify : **+ New › Resource** › choisir le dépôt GitHub
   (« Public Repository » ou « Private Repository (with GitHub App) »).
2. Réglages :
   - **Branch** : la branche à déployer (ex. `main`)
   - **Build Pack** : `Docker Compose`
   - **Base Directory** : `/web`
   - **Docker Compose Location** : `/docker-compose.coolify.yml`
3. Cliquer **Continue**. Coolify affiche les services `db`, `backend`, `web`.
   Sur le service **web**, mettre le domaine :
   `https://britannia-pub.ch,https://www.britannia-pub.ch`
   (enregistrements DNS **A** de ces domaines → IP du serveur Coolify).
4. Onglet **Environment Variables** : les mots de passe sont générés
   automatiquement. `SERVICE_PASSWORD_ADMIN` est le **mot de passe admin du
   patron** (identifiant : `patron`). On peut le remplacer avant le 1er déploiement.
5. **Deploy**. Au premier démarrage, le contenu du site actuel est importé.

Site : `https://britannia-pub.ch` — admin : `https://britannia-pub.ch/admin`.
Les photos et la base sont dans des volumes persistants (conservés entre les
déploiements). Coolify peut aussi programmer des sauvegardes de la base.

---

## Mise en ligne sur un VPS Infomaniak (sans Coolify)

### 1. Préparer le serveur (une seule fois)

VPS Infomaniak sous **Ubuntu 24.04**. Dans le Manager Infomaniak, ouvrir les
ports **80** et **443** dans le pare-feu du VPS. Puis, connecté en SSH :

```bash
curl -fsSL https://get.docker.com | sudo sh
```

```bash
sudo usermod -aG docker $USER && newgrp docker
```

### 2. DNS

Dans la zone DNS du domaine, faire pointer `britannia-pub.ch` et
`www.britannia-pub.ch` (enregistrements **A**) vers l'adresse IP du VPS.
(Le fichier `CNAME` du dépôt concerne GitHub Pages : il faudra retirer le
domaine de GitHub Pages lors de la bascule.)

### 3. Récupérer le projet et configurer

```bash
git clone https://github.com/fcsmelvyn/Britannia-Pub.git && cd Britannia-Pub/web
```

```bash
cp .env.example .env
```

Générer une clé secrète et la coller dans `DJANGO_SECRET_KEY` :

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
```

Puis éditer `.env` (`nano .env`) : mots de passe PostgreSQL, identifiant et
mot de passe du compte admin du patron.

### 4. Lancer

```bash
docker compose up -d --build
```

Au premier démarrage, automatiquement :
- la base de données est créée,
- le compte admin du patron est créé (valeurs du `.env`),
- les textes et images du site actuel sont importés depuis `../images`,
- Caddy obtient le certificat HTTPS Let's Encrypt.

Le site est en ligne sur `https://britannia-pub.ch`, l'admin sur `https://britannia-pub.ch/admin`.

### Mettre à jour le site après une modification du code

```bash
git pull && docker compose up -d --build
```

### Sauvegardes

Base de données :

```bash
docker compose exec db pg_dump -U britannia britannia > sauvegarde-$(date +%F).sql
```

Images envoyées depuis l'admin :

```bash
docker run --rm -v web_media:/m -v "$PWD":/b alpine tar czf /b/media-$(date +%F).tar.gz -C /m .
```

### Commandes utiles

- Voir les journaux : `docker compose logs -f`
- Changer le mot de passe admin : `docker compose exec backend python manage.py changepassword patron`
- Réimporter le contenu d'origine (efface photos et événements) : `docker compose exec backend python manage.py import_site --force`

---

## Développement en local (sans Docker)

```bash
cd backend && python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
```

```bash
python manage.py migrate && python manage.py import_site && python manage.py createsuperuser
```

```bash
python manage.py runserver
```

Dans un autre terminal :

```bash
cd frontend && npm install && npm run dev
```

Site : http://localhost:5173 — admin : http://localhost:5173/admin
