import { registry } from "@web/core/registry";

// Account menu (avatar, top right): remove the two entries that lead to
// odoo.com, which mean nothing to clinic staff and send them off-site.
//   odoo_account  "Mon compte Odoo.com" -> accounts.odoo.com
//   support       "Aide" -> session.support_url, which core sets to
//                 https://www.odoo.com/buy (Odoo's sales page, not help)
// Kept: shortcuts, online status, preferences, install app, log out.
// koma_branding loads after web, so both entries are registered by now.
const userMenuItems = registry.category("user_menuitems");
for (const key of ["odoo_account", "support"]) {
    if (userMenuItems.contains(key)) {
        userMenuItems.remove(key);
    }
}
