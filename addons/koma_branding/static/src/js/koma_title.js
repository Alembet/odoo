import { titleService } from "@web/core/browser/title_service";
import { Dialog } from "@web/core/dialog/dialog";
import { patch } from "@web/core/utils/patch";

const BRAND = "Polyclinique Koma";
const BRAND_PART = "zz_koma_brand";

// Browser tab: "<page> - Polyclinique Koma" instead of "<page>" / "Odoo".
// Parts are joined in insertion order, so the brand part is removed and
// re-added after every update: it always comes last, and a narrow tab shows
// the page name first. With no page part, the tab reads "Polyclinique Koma".
patch(titleService, {
    start() {
        const service = super.start(...arguments);
        const setParts = service.setParts;
        service.setParts = (parts) => {
            setParts({ ...parts, [BRAND_PART]: null });
            setParts({ [BRAND_PART]: BRAND });
        };
        service.setParts({});
        return service;
    },
});

// Dialogs opened without an explicit title said "Odoo".
Dialog.defaultProps = { ...Dialog.defaultProps, title: BRAND };
