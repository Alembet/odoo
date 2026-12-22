{
    "name": "Koma - Identité visuelle (site web)",
    "summary": "Volet site web de l'identité Polyclinique Koma : logo, coordonnées, couleurs et polices du site",
    "description": """
Complément de koma_branding pour l'application Site Web. Il s'installe tout
seul quand Site Web et koma_branding sont présents, et disparaît avec Site Web.

* logo et favicon du site ;
* coordonnées de la clinique dans l'en-tête, le pied de page et /contactus
  (source : koma-spa/src/data/contact.js) ;
* palette et polices du site (Open Sans, Montserrat) servies localement ;
* suppression du preconnect vers fonts.gstatic.com.

Séparé de koma_branding pour que la désinstallation du site web n'emporte
pas l'identité du back-office et de la page de connexion.
""",
    "author": "Polyclinique Koma",
    "website": "https://koma-ga.com",
    "category": "Hidden/Theme",
    "version": "19.0.1.0.0",
    "license": "LGPL-3",
    "depends": ["koma_branding", "website"],
    "data": [
        "data/website_data.xml",
        "views/website_templates.xml",
        "views/website_contact.xml",
    ],
    "assets": {
        # Right after koma_branding's variables, which define $koma-navy and
        # $koma-crimson, and still before every `!default` in website's.
        "web._assets_primary_variables": [
            ("after", "koma_branding/static/src/scss/primary_variables.scss",
             "koma_branding_website/static/src/scss/website_variables.scss"),
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": True,
}
