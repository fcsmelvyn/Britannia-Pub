from datetime import timedelta

from django.db.models import Q
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Evenement, ImageMenu, Parametres, PhotoAccueil


def url(f):
    return f.url if f else None


@api_view(["GET"])
def site(request):
    """Tout le contenu public du site en un seul appel.

    Les éléments masqués dans l'admin ne sont jamais envoyés.
    """
    p = Parametres.load()

    def si(flag, value):
        return value if flag else None

    reseaux = []
    if p.afficher_lien_maps and p.lien_google_maps:
        reseaux.append({"type": "maps", "url": p.lien_google_maps})
    if p.afficher_facebook and p.lien_facebook:
        reseaux.append({"type": "facebook", "url": p.lien_facebook})
    if p.afficher_instagram and p.lien_instagram:
        reseaux.append({"type": "instagram", "url": p.lien_instagram})

    accueil = {
        "logo": si(p.afficher_logo, url(p.logo)),
        "titre": si(p.afficher_titre, p.titre),
        "photos": [
            {"id": ph.id, "image": ph.image.url, "description": ph.description}
            for ph in PhotoAccueil.objects.filter(visible=True)
        ] if p.afficher_galerie else [],
        "underbrit": {
            "titre": p.underbrit_titre,
            "paragraphes": [t.strip() for t in p.underbrit_texte.split("\n\n") if t.strip()],
            "image": si(p.afficher_underbrit_image, url(p.underbrit_image)),
        } if p.afficher_underbrit else None,
        "contact": {
            "titre": p.contact_titre,
            "adresse": si(p.afficher_adresse, p.adresse),
            "telephone": si(p.afficher_telephone, p.telephone),
            "email": si(p.afficher_email, p.email),
            "horaires": si(p.afficher_horaires, [l.strip() for l in p.horaires.splitlines() if l.strip()]),
        } if p.afficher_contact else None,
        "carte": si(p.afficher_carte, p.google_maps_embed or None),
    }

    hier = timezone.localdate() - timedelta(days=1)
    evts = Evenement.objects.filter(visible=True).exclude(
        Q(masquer_apres_date=True) & Q(date__lte=hier)
    )

    def liste(cat):
        return [
            {"id": e.id, "titre": e.titre, "image": e.image.url, "date": e.date}
            for e in evts.filter(categorie=cat)
        ]

    evenements = {
        "annuels": {"titre": p.evenements_titre, "liste": liste(Evenement.ANNUEL)}
        if p.afficher_evenements_annuels else None,
        "a_venir": {"titre": p.evenements_a_venir_titre, "liste": liste(Evenement.A_VENIR)}
        if p.afficher_evenements_a_venir else None,
    }

    def images_menu(page):
        return [
            {"id": im.id, "image": im.image.url, "description": im.description}
            for im in ImageMenu.objects.filter(visible=True, page=page)
        ]

    onglets = [{"chemin": "/", "nom": "Accueil"}]
    if p.afficher_onglet_menu:
        onglets.append({"chemin": "/menu", "nom": p.menu_nom_onglet})
    if p.afficher_onglet_evenements:
        onglets.append({"chemin": "/evenements", "nom": "Evénements"})
    if p.afficher_onglet_livraison:
        onglets.append({"chemin": "/livraison", "nom": p.livraison_nom_onglet})

    menu = {"titre": p.menu_titre, "images": images_menu(ImageMenu.MENU)} if p.afficher_onglet_menu else None
    livraison = {
        "titre": p.livraison_titre,
        "intro": p.livraison_intro,
        "sous_titre": p.livraison_sous_titre,
        "logo": url(p.livraison_logo),
        "images": images_menu(ImageMenu.LIVRAISON),
    } if p.afficher_onglet_livraison else None

    return Response({
        "onglets": onglets,
        "bouton_admin": p.afficher_bouton_admin,
        "accueil": accueil,
        "evenements": evenements if p.afficher_onglet_evenements else None,
        "menu": menu,
        "livraison": livraison,
        "reseaux": reseaux,
    })
