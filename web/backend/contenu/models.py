from django.core.validators import FileExtensionValidator
from django.db import models

from .images import optimise

IMAGE_EXT = ["jpg", "jpeg", "png", "webp", "gif", "svg"]


def afficher(label):
    return models.BooleanField(f"Afficher {label}", default=True)


class Parametres(models.Model):
    """Contenu général du site (une seule fiche)."""

    # --- En-tête de l'accueil ---
    afficher_logo = afficher("le logo")
    logo = models.FileField(
        "Logo (accueil)",
        upload_to="site/",
        validators=[FileExtensionValidator(IMAGE_EXT)],
        blank=True,
        help_text="Grand logo affiché en haut de la page d'accueil (SVG ou PNG transparent conseillé).",
    )
    afficher_titre = afficher("le titre")
    titre = models.CharField("Titre principal", max_length=100, default="Britannia Pub")

    # --- Galerie ---
    afficher_galerie = afficher("la galerie photos")

    # --- Underbrit ---
    afficher_underbrit = afficher("la section Underbrit")
    underbrit_titre = models.CharField(
        "Titre de la section", max_length=150, default="L’Underbrit – Salle privatisée"
    )
    underbrit_texte = models.TextField(
        "Texte de la section",
        blank=True,
        help_text="Laissez une ligne vide entre deux paragraphes. Entourez un mot de **deux astérisques** pour le mettre en gras.",
    )
    afficher_underbrit_image = afficher("la photo")
    underbrit_image = models.ImageField("Photo", upload_to="site/", blank=True)

    # --- Contact ---
    afficher_contact = afficher("la section contact")
    contact_titre = models.CharField(
        "Titre de la section", max_length=150, default="Des questions ? Contacte-nous."
    )
    afficher_adresse = afficher("l'adresse")
    adresse = models.CharField("Adresse", max_length=200, default="Rue de l'Hôtel-de-Ville 2, 1920 Martigny")
    afficher_telephone = afficher("le téléphone")
    telephone = models.CharField("Téléphone", max_length=50, default="027 723 53 03")
    afficher_email = afficher("l'e-mail")
    email = models.EmailField("E-mail", default="info@britannia-pub.ch")
    afficher_horaires = afficher("les horaires")
    horaires = models.TextField(
        "Horaires",
        default="Lun - Jeu : 9H00 - 1H00\nVen : 9H00 - 2H00\nSam : 11H00 - 2H00\nDim : 16H00 - 1H00",
        help_text="Une ligne par jour.",
    )

    # --- Carte ---
    afficher_carte = afficher("la carte Google Maps")
    google_maps_embed = models.URLField(
        "Lien d'intégration Google Maps",
        max_length=1000,
        blank=True,
        help_text="Google Maps › Partager › Intégrer une carte › copier uniquement l'adresse src=\"…\".",
    )

    # --- Pied de page ---
    afficher_lien_maps = afficher("l'icône Google Maps")
    lien_google_maps = models.URLField(
        "Lien Google Maps", blank=True, default="https://www.google.com/maps/place/Britannia+Pub/"
    )
    afficher_facebook = afficher("l'icône Facebook")
    lien_facebook = models.URLField(
        "Lien Facebook", blank=True, default="https://www.facebook.com/MyBritanniaPub/photos"
    )
    afficher_instagram = afficher("l'icône Instagram")
    lien_instagram = models.URLField(
        "Lien Instagram", blank=True, default="https://www.instagram.com/britanniapub1920/"
    )

    # --- Page événements ---
    afficher_evenements_annuels = afficher("les événements annuels")
    evenements_titre = models.CharField(
        "Titre « événements annuels »", max_length=150, default="Événements annuels"
    )
    afficher_evenements_a_venir = afficher("les événements à venir")
    evenements_a_venir_titre = models.CharField(
        "Titre « événements à venir »", max_length=150, default="Événements à venir"
    )

    # --- Onglets du menu de navigation ---
    afficher_onglet_evenements = models.BooleanField("Afficher l'onglet Événements", default=True)
    afficher_bouton_admin = models.BooleanField(
        "Afficher le bouton « Admin » sur le site",
        default=True,
        help_text="Petit bouton en haut à droite du site qui mène à cette administration.",
    )
    afficher_onglet_menu = models.BooleanField(
        "Afficher l'onglet « Britannia pub menu »",
        default=False,
        help_text="Active la page avec la carte et les formules.",
    )
    afficher_onglet_livraison = models.BooleanField(
        "Afficher l'onglet « Menus en livraison »",
        default=False,
        help_text="Active la page Uber Eats / Smood.",
    )

    # --- Page « Britannia pub menu » ---
    menu_nom_onglet = models.CharField("Nom de l'onglet", max_length=50, default="Britannia pub menu")
    menu_titre = models.CharField("Titre de la page", max_length=150, default="Britannia Pub Menu")

    # --- Page « Menus en livraison » ---
    livraison_nom_onglet = models.CharField("Nom de l'onglet", max_length=50, default="Menus en livraison")
    livraison_titre = models.CharField("Titre de la page", max_length=150, default="Menus en livraison")
    livraison_intro = models.TextField(
        "Texte d'introduction",
        blank=True,
        default="Retrouvez nos plats disponibles sur place et en livraison via **Uber Eats** et **Smood**.",
        help_text="Entourez un mot de **deux astérisques** pour le mettre en gras.",
    )
    livraison_sous_titre = models.CharField("Sous-titre", max_length=150, default="Uber Eats & Smood")
    livraison_logo = models.ImageField("Logo des plateformes", upload_to="site/", blank=True)

    class Meta:
        verbose_name = "Paramètres du site"
        verbose_name_plural = "Paramètres du site"

    def __str__(self):
        return "Paramètres du site"

    def save(self, *args, **kwargs):
        self.pk = 1  # une seule fiche possible
        optimise(self.underbrit_image)
        optimise(self.livraison_logo)
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class PhotoAccueil(models.Model):
    """Photos de la grille de la page d'accueil."""

    image = models.ImageField("Photo", upload_to="accueil/")
    description = models.CharField(
        "Description", max_length=200, blank=True, help_text="Texte alternatif (accessibilité / Google)."
    )
    ordre = models.PositiveIntegerField("Ordre", default=0, db_index=True)
    visible = models.BooleanField("Visible", default=True, help_text="Décochez pour masquer du site sans supprimer.")

    class Meta:
        verbose_name = "Photo de l'accueil"
        verbose_name_plural = "Photos de l'accueil"
        ordering = ["ordre", "id"]

    def __str__(self):
        return self.description or f"Photo n°{self.pk}"

    def save(self, *args, **kwargs):
        optimise(self.image)
        super().save(*args, **kwargs)


class Evenement(models.Model):
    """Affiches de la page Événements."""

    ANNUEL = "annuel"
    A_VENIR = "a_venir"
    CATEGORIES = [(ANNUEL, "Événements annuels (programme)"), (A_VENIR, "Événements à venir")]

    titre = models.CharField("Titre", max_length=200)
    categorie = models.CharField("Catégorie", max_length=20, choices=CATEGORIES, default=A_VENIR)
    image = models.ImageField("Affiche", upload_to="evenements/")
    date = models.DateField(
        "Date", blank=True, null=True, help_text="Optionnel : les événements à venir sont triés par date."
    )
    masquer_apres_date = models.BooleanField(
        "Masquer automatiquement une fois passé",
        default=False,
        help_text="Si coché, l'affiche disparaît du site le lendemain de la date.",
    )
    ordre = models.PositiveIntegerField("Ordre", default=0, db_index=True)
    visible = models.BooleanField("Visible", default=True, help_text="Décochez pour masquer du site sans supprimer.")

    class Meta:
        verbose_name = "Événement"
        verbose_name_plural = "Événements"
        ordering = ["categorie", "ordre", "date", "id"]

    def __str__(self):
        return self.titre

    def save(self, *args, **kwargs):
        optimise(self.image)
        super().save(*args, **kwargs)


class ImageMenu(models.Model):
    """Images des pages « Britannia pub menu » et « Menus en livraison »."""

    MENU = "menu"
    LIVRAISON = "livraison"
    PAGES = [(MENU, "Britannia pub menu (carte & formules)"), (LIVRAISON, "Menus en livraison")]

    page = models.CharField("Page", max_length=20, choices=PAGES, default=MENU)
    image = models.ImageField("Image", upload_to="menus/")
    description = models.CharField(
        "Description", max_length=200, blank=True, help_text="Texte alternatif (accessibilité / Google)."
    )
    ordre = models.PositiveIntegerField("Ordre", default=0, db_index=True)
    visible = models.BooleanField("Visible", default=True, help_text="Décochez pour masquer du site sans supprimer.")

    class Meta:
        verbose_name = "Image de menu"
        verbose_name_plural = "Images des menus"
        ordering = ["page", "ordre", "id"]

    def __str__(self):
        return self.description or f"Image n°{self.pk}"

    def save(self, *args, **kwargs):
        optimise(self.image)
        super().save(*args, **kwargs)
