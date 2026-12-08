# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from odoo.tools.translate import TranslationImporter, get_po_paths


def post_init_hook(env):
    """Aplica las traducciones del módulo pisando las existentes.

    Al instalar, Odoo carga las traducciones sin sobrescribir, por lo que
    "Facturación" (de account/base) se mantendría. Además, la categoría y el
    registro ir.module.module de account son noupdate, y un overwrite común
    no los pisa: hace falta force_overwrite.
    """
    langs = [code for code, _name in env["res.lang"].get_installed() if code != "en_US"]
    if not langs:
        return
    importer = TranslationImporter(env.cr, verbose=False)
    for lang in langs:
        for path in get_po_paths("account_usability_es", lang):
            importer.load_file(path, lang)
    importer.save(force_overwrite=True)
