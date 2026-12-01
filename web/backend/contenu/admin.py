from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from django.db import models
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from unfold.decorators import display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm
from unfold.widgets import UnfoldBooleanSwitchWidget

from .models import Evenement, ImageMenu, Parametres, PhotoAccueil

# Les cases « Afficher … » deviennent des interrupteurs.
INTERRUPTEURS = {models.BooleanField: {"widget": UnfoldBooleanSwitchWidget}}


def apercu(image, hauteur=80):
    if not image:
        return "—"
    return format_html(
        '<img src="{}" style="height:{}px;border-radius:8px;object-fit:cover" />', image.url, hauteur
    )


# ---------------------------------------------------------------------------
# Utilisateurs et groupes avec le thème
# ---------------------------------------------------------------------------
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


# ---------------------------------------------------------------------------
# Paramètres du site (fiche unique, rangée en onglets)
# ---------------------------------------------------------------------------
@admin.register(Parametres)
class ParametresAdmin(ModelAdmin):
    formfield_overrides = INTERRUPTEURS
    readonly_fields = ["apercu_logo", "apercu_underbrit", "apercu_livraison_logo"]
    fieldsets = [
        ("Onglets du site", {
            "classes": ["tab"],
            "description": "Activez ou désactivez les pages visibles dans le menu du haut.",
            "fields": [
                "afficher_onglet_evenements",
                "afficher_onglet_menu",
                "afficher_onglet_livraison",
                "afficher_bouton_admin",
            ],
        }),
        ("Accueil", {
            "classes": ["tab"],
            "fields": [
                "afficher_logo", "logo", "apercu_logo",
                "afficher_titre", "titre",
                "afficher_galerie",
            ],
            "description": "Les photos de la galerie se gèrent dans « Photos de l'accueil ».",
        }),
        ("Underbrit", {
            "classes": ["tab"],
            "fields": [
                "afficher_underbrit", "underbrit_titre", "underbrit_texte",
                "afficher_underbrit_image", "underbrit_image", "apercu_underbrit",
            ],
        }),
        ("Contact & carte", {
            "classes": ["tab"],
            "fields": [
                "afficher_contact", "contact_titre",
                "afficher_adresse", "adresse",
                "afficher_telephone", "telephone",
                "afficher_email", "email",
                "afficher_horaires", "horaires",
                "afficher_carte", "google_maps_embed",
            ],
        }),
        ("Réseaux sociaux", {
            "classes": ["tab"],
            "fields": [
                "afficher_lien_maps", "lien_google_maps",
                "afficher_facebook", "lien_facebook",
                "afficher_instagram", "lien_instagram",
            ],
        }),
        ("Événements", {
            "classes": ["tab"],
            "fields": [
                "afficher_evenements_annuels", "evenements_titre",
                "afficher_evenements_a_venir", "evenements_a_venir_titre",
            ],
            "description": "Les affiches se gèrent dans « Événements ».",
        }),
        ("Britannia pub menu", {
            "classes": ["tab"],
            "fields": ["menu_nom_onglet", "menu_titre"],
            "description": "Les images (carte, formules) se gèrent dans « Images des menus ».",
        }),
        ("Menus en livraison", {
            "classes": ["tab"],
            "fields": [
                "livraison_nom_onglet", "livraison_titre", "livraison_intro",
                "livraison_sous_titre", "livraison_logo", "apercu_livraison_logo",
            ],
            "description": "Les images des plats se gèrent dans « Images des menus ».",
        }),
    ]

    @admin.display(description="Aperçu du logo")
    def apercu_logo(self, obj):
        return apercu(obj.logo, 120)

    @admin.display(description="Aperçu de la photo")
    def apercu_underbrit(self, obj):
        return apercu(obj.underbrit_image, 160)

    @admin.display(description="Aperçu du logo")
    def apercu_livraison_logo(self, obj):
        return apercu(obj.livraison_logo, 80)

    def has_add_permission(self, request):
        return not Parametres.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Un clic sur « Paramètres du site » ouvre directement la fiche.
        obj = Parametres.load()
        return redirect(reverse("admin:contenu_parametres_change", args=[obj.pk]))


# ---------------------------------------------------------------------------
# Listes d'images (ordre par glisser-déposer)
# ---------------------------------------------------------------------------
class ImagesAdmin(ModelAdmin):
    formfield_overrides = INTERRUPTEURS
    ordering_field = "ordre"
    hide_ordering_field = True
    list_editable = ["visible"]
    list_filter = ["visible"]
    readonly_fields = ["grand_apercu"]
    actions = ["rendre_visible", "masquer"]
    list_per_page = 100

    def save_model(self, request, obj, form, change):
        if not change:  # une nouvelle image se place à la fin de la liste
            dernier = type(obj).objects.aggregate(m=models.Max("ordre"))["m"]
            obj.ordre = (dernier or 0) + 10
        super().save_model(request, obj, form, change)

    @display(description="Image")
    def miniature(self, obj):
        return apercu(obj.image)

    @admin.display(description="Aperçu")
    def grand_apercu(self, obj):
        return apercu(obj.image, 300)

    @admin.action(description="Afficher la sélection sur le site")
    def rendre_visible(self, request, queryset):
        queryset.update(visible=True)

    @admin.action(description="Masquer la sélection du site")
    def masquer(self, request, queryset):
        queryset.update(visible=False)


@admin.register(PhotoAccueil)
class PhotoAccueilAdmin(ImagesAdmin):
    list_display = ["miniature", "description", "visible"]
    list_display_links = ["miniature", "description"]
    fields = ["image", "grand_apercu", "description", "visible"]


@admin.register(Evenement)
class EvenementAdmin(ImagesAdmin):
    list_display = ["miniature", "titre", "categorie", "date", "visible"]
    list_display_links = ["miniature", "titre"]
    list_filter = ["categorie", "visible"]
    search_fields = ["titre"]
    fields = ["titre", "categorie", "image", "grand_apercu", "date", "masquer_apres_date", "visible"]


@admin.register(ImageMenu)
class ImageMenuAdmin(ImagesAdmin):
    list_display = ["miniature", "description", "page", "visible"]
    list_display_links = ["miniature", "description"]
    list_filter = ["page", "visible"]
    fields = ["page", "image", "grand_apercu", "description", "visible"]
