{
    "name": "Koma - Identité visuelle",
    "summary": "Logo, couleurs, favicon et titre Polyclinique Koma pour le back-office et le portail Odoo",
    "description": """
Applique l'identité visuelle de la Polyclinique Koma à Odoo 19 Community :

* palette du logo : bleu marine #363865 (barre de navigation, boutons principaux)
  et rouge Koma #961d20 en accent ;
* Montserrat pour les titres, servie localement par Odoo (aucun appel externe) ;
* logo, favicon et nom de l'établissement (société principale) ;
* titre des onglets « Polyclinique Koma » au lieu de « Odoo » ;
* « Odoo » remplacé par « Polyclinique KOMA » dans les textes de l'interface,
  le nom du robot de Discussion et le pied des e-mails ;
* page de connexion à la marque, sans lien « Powered by Odoo ».

Aucune ressource tierce n'est chargée (pas de Google Fonts, pas de CDN) :
aucune adresse IP du personnel ne part vers un tiers depuis le back-office.

Le volet site web (logo du site, coordonnées, polices du site) est dans
koma_branding_website, installé automatiquement avec l'application Site Web.

Réversible : désinstaller le module rétablit l'apparence d'origine. Le logo,
le nom et les couleurs de rapport écrits sur la société restent, car ce sont
des données (modifiables dans Paramètres > Sociétés).
""",
    "author": "Polyclinique Koma",
    "website": "https://koma-ga.com",
    "category": "Hidden/Theme",
    "version": "19.0.1.0.0",
    "license": "LGPL-3",
    "depends": ["web", "mail"],
    "data": [
        "data/branding_data.xml",
        "data/bot_data.xml",
        "views/webclient_templates.xml",
        "views/mail_templates.xml",
    ],
    "assets": {
        # Prepended so our values win over every `!default` in web's variables.
        "web._assets_primary_variables": [
            ("prepend", "koma_branding/static/src/scss/primary_variables.scss"),
        ],
        "web.assets_backend": [
            "koma_branding/static/src/scss/koma_fonts.scss",
            "koma_branding/static/src/scss/koma_backend.scss",
            "koma_branding/static/src/js/koma_title.js",
            "koma_branding/static/src/js/koma_user_menu.js",
        ],
        "web.assets_frontend": [
            "koma_branding/static/src/scss/koma_fonts.scss",
            "koma_branding/static/src/scss/koma_login.scss",
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
}
