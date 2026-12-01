from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html

from .models import Evenement, Parametres, PhotoAccueil


def apercu(image, hauteur=80):
    if not image:
        return "—"
    return format_html(
        '<img src="{}" style="height:{}px;border-radius:6px;object-fit:cover" />', image.url, hauteur
    )


@admin.register(Parametres)
class ParametresAdmin(admin.ModelAdmin):
    readonly_fields = ["apercu_logo", "apercu_underbrit"]
    fieldsets = [
        ("Accueil – en-tête", {
            "fields": ["afficher_logo", "logo", "apercu_logo", "afficher_titre", "titre"],
        }),
        ("Accueil – galerie photos", {
            "fields": ["afficher_galerie"],
            "description": "Les photos se gèrent dans « Photos de l'accueil ».",
        }),
        ("Accueil – salle Underbrit", {
            "fields": [
                "afficher_underbrit", "underbrit_titre", "underbrit_texte",
                "afficher_underbrit_image", "underbrit_image", "apercu_underbrit",
            ],
        }),
        ("Accueil – contact", {
            "fields": [
                "afficher_contact", "contact_titre",
                ("afficher_adresse", "adresse"),
                ("afficher_telephone", "telephone"),
                ("afficher_email", "email"),
                "afficher_horaires", "horaires",
            ],
        }),
        ("Accueil – carte", {"fields": ["afficher_carte", "google_maps_embed"]}),
        ("Pied de page – réseaux", {
            "fields": [
                ("afficher_lien_maps", "lien_google_maps"),
                ("afficher_facebook", "lien_facebook"),
                ("afficher_instagram", "lien_instagram"),
            ],
        }),
        ("Page événements", {
            "fields": [
                "afficher_evenements_annuels", "evenements_titre",
                "afficher_evenements_a_venir", "evenements_a_venir_titre",
            ],
            "description": "Les affiches se gèrent dans « Événements ».",
        }),
    ]

    @admin.display(description="Aperçu du logo")
    def apercu_logo(self, obj):
        return apercu(obj.logo, 120)

    @admin.display(description="Aperçu de la photo")
    def apercu_underbrit(self, obj):
        return apercu(obj.underbrit_image, 160)

    def has_add_permission(self, request):
        return not Parametres.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Un clic sur « Paramètres du site » ouvre directement la fiche.
        obj = Parametres.load()
        return redirect(reverse("admin:contenu_parametres_change", args=[obj.pk]))


@admin.register(PhotoAccueil)
class PhotoAccueilAdmin(admin.ModelAdmin):
    list_display = ["miniature", "description", "ordre", "visible"]
    list_display_links = ["miniature", "description"]
    list_editable = ["ordre", "visible"]
    list_filter = ["visible"]
    readonly_fields = ["grand_apercu"]
    fields = ["image", "grand_apercu", "description", "ordre", "visible"]
    actions = ["rendre_visible", "masquer"]

    @admin.display(description="Photo")
    def miniature(self, obj):
        return apercu(obj.image)

    @admin.display(description="Aperçu")
    def grand_apercu(self, obj):
        return apercu(obj.image, 250)

    @admin.action(description="Afficher les photos sélectionnées")
    def rendre_visible(self, request, queryset):
        queryset.update(visible=True)

    @admin.action(description="Masquer les photos sélectionnées")
    def masquer(self, request, queryset):
        queryset.update(visible=False)


@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):
    list_display = ["miniature", "titre", "categorie", "date", "ordre", "visible"]
    list_display_links = ["miniature", "titre"]
    list_editable = ["ordre", "visible"]
    list_filter = ["categorie", "visible"]
    search_fields = ["titre"]
    readonly_fields = ["grand_apercu"]
    fields = ["titre", "categorie", "image", "grand_apercu", "date", "masquer_apres_date", "ordre", "visible"]
    actions = ["rendre_visible", "masquer"]

    @admin.display(description="Affiche")
    def miniature(self, obj):
        return apercu(obj.image)

    @admin.display(description="Aperçu")
    def grand_apercu(self, obj):
        return apercu(obj.image, 300)

    @admin.action(description="Afficher les événements sélectionnés")
    def rendre_visible(self, request, queryset):
        queryset.update(visible=True)

    @admin.action(description="Masquer les événements sélectionnés")
    def masquer(self, request, queryset):
        queryset.update(visible=False)
