"""Importe le contenu du site statique actuel dans la base de données.

Usage : python manage.py import_site [--source /chemin/vers/images] [--force]
"""
from datetime import date
from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError

from contenu.models import Evenement, ImageMenu, Parametres, PhotoAccueil

PHOTOS = [
    ("terasse.jpeg", "Terrasse principale"),
    ("entrée.jpeg", "Entrée à gauche du Brit"),
    ("tireuse.png", "Tireuse du bar"),
    ("biere.jpeg", "Les bières en bouteille"),
    ("fumoire.png", "Fumoir intérieur"),
    ("flechette.png", "Le coin fléchettes"),
    ("porte_underbrit.jpeg", "La porte de l'Underbrit"),
    ("chill.png", "La piste de danse"),
    ("entre_cuisine.png", "Entrée cuisine"),
]

EVENEMENTS = [
    ("Programme annuel", Evenement.ANNUEL, "programme.jpeg", None),
    ("Cooling Break – reprises acoustiques", Evenement.A_VENIR, "4-12-26.jpg", date(2026, 12, 4)),
]

MENU = [
    ("carte.jpeg", "Carte du menu"),
    ("Formule_pizza.jpeg", "Formule pizza"),
    ("Formule_burger.jpeg", "Formule burger"),
]

UNDERBRIT = (
    "Le Britannia Pub dispose également d’une salle privée : **l’Underbrit**. "
    "Cet espace est idéal pour l’organisation de **soirées privées**, **anniversaires**, "
    "**événements entre amis** ou **événements d’entreprise**.\n\n"
    "Ambiance conviviale, musique, espace dédié et possibilité d’adapter la soirée selon vos envies. "
    "La salle Underbrit est mise gratuitement à disposition, avec une consommation obligatoire pour "
    "les participants. Pour toute demande de réservation ou d’information, n’hésitez pas à nous contacter."
)

MAPS = (
    "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d6656.929026716275!2d7.070206076844917"
    "!3d46.10062497109159!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x478ec9d17fe8b8c7"
    "%3A0x8e5212f1ad8052a8!2sBritannia%20Pub!5e1!3m2!1sfr!2sch!4v1762344241364!5m2!1sfr!2sch"
)


class Command(BaseCommand):
    help = "Importe les textes et images du site actuel (à lancer une seule fois)."

    def add_arguments(self, parser):
        parser.add_argument("--source", default=str(settings.SEED_IMAGES_DIR))
        parser.add_argument("--force", action="store_true", help="Réimporter même si du contenu existe.")

    def handle(self, source, force, **_):
        src = Path(source)
        if not src.is_dir():
            raise CommandError(f"Dossier d'images introuvable : {src}")
        if force:
            PhotoAccueil.objects.all().delete()
            Evenement.objects.all().delete()
            ImageMenu.objects.all().delete()

        def fichier(nom):
            with open(src / nom, "rb") as f:
                return File(BytesIO(f.read()), name=nom)

        # Chaque partie n'est importée que si elle est encore vide : on peut
        # relancer la commande sans risque (nouvelles parties ajoutées seulement).
        p = Parametres.load()
        if not PhotoAccueil.objects.exists():
            p.logo = fichier("logo_blanc.svg")
            p.underbrit_image = fichier("underbrit.jpeg")
            p.underbrit_texte = UNDERBRIT
            p.google_maps_embed = MAPS
            p.save()
            for i, (nom, desc) in enumerate(PHOTOS):
                PhotoAccueil.objects.create(image=fichier(nom), description=desc, ordre=i * 10)
                self.stdout.write(f"  photo : {nom}")

        if not Evenement.objects.exists():
            for i, (titre, cat, nom, jour) in enumerate(EVENEMENTS):
                Evenement.objects.create(
                    titre=titre, categorie=cat, image=fichier(nom), date=jour, ordre=i * 10
                )
                self.stdout.write(f"  événement : {titre}")

        if not ImageMenu.objects.exists():
            if not p.livraison_logo and (src / "logo_livraison.png").exists():
                p.livraison_logo = fichier("logo_livraison.png")
                p.save()
            for i, (nom, desc) in enumerate(MENU):
                ImageMenu.objects.create(page=ImageMenu.MENU, image=fichier(nom), description=desc, ordre=i * 10)
                self.stdout.write(f"  menu : {nom}")
            for i in range(1, 20):
                nom = f"menu/menu{i}.jpeg"
                if (src / nom).exists():
                    ImageMenu.objects.create(
                        page=ImageMenu.LIVRAISON, image=fichier(nom), description=f"Menu {i}", ordre=i * 10
                    )
            self.stdout.write("  menus en livraison importés")

        self.stdout.write(self.style.SUCCESS("Import terminé."))
