import base64

from odoo import api, models
from odoo.tools.misc import file_open


class ResPartner(models.Model):
    _inherit = "res.partner"

    @api.model
    def _koma_rebrand_root_partner(self):
        """Name the Discuss system bot ("OdooBot") after the clinic, with its seal.

        Called from data/bot_data.xml. A <record> there would be skipped on
        upgrade: base.partner_root is owned by base and flagged noupdate.
        """
        bot = self.env.ref("base.partner_root", raise_if_not_found=False)
        if not bot:
            return
        with file_open("koma_branding/static/img/logo.png", "rb") as f:
            logo = base64.b64encode(f.read())
        bot.with_context(active_test=False).write({"name": "Polyclinique KOMA", "image_1920": logo})
