import re

from odoo import api, models

BRAND = "Polyclinique KOMA"

# "Odoo" as a whole word, except where the swap would produce nonsense:
#   "Odoo.com"          a domain ("Polyclinique KOMA.com" does not exist)
#   "Odoo Entreprise"   a product upsell ("via Polyclinique KOMA Entreprise")
# "OdooBot" is a single word and is not matched; the bot is renamed in data.
_ODOO = re.compile(r"\bOdoo\b(?!\.com|\s+(?:Entreprise|Enterprise)\b)")


def rebrand(text):
    return _ODOO.sub(BRAND, text) if "Odoo" in text else text


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @api.model
    def _get_translations_for_webclient(self, modules, lang):
        """Interface strings sent to the browser, with "Odoo" rebranded.

        Done here rather than in the browser: both the cold and hot paths of
        /web/webclient/translations go through this method, and the
        translation hash is computed from its output, so a browser holding
        the old cached strings sees a new hash and refetches them.
        The per-module payloads are read-only and shared: copy, never mutate.
        """
        translations, lang_params = super()._get_translations_for_webclient(modules, lang)
        rebranded = {}
        for module, payload in translations.items():
            messages = payload.get("messages") or ()
            if not any("Odoo" in m["string"] for m in messages):
                rebranded[module] = payload
                continue
            rebranded[module] = {
                **payload,
                "messages": tuple(
                    {**m, "string": rebrand(m["string"])} if "Odoo" in m["string"] else m
                    for m in messages
                ),
            }
        return rebranded, lang_params
