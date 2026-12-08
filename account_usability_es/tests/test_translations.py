# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from lxml import etree

from odoo.tests import TransactionCase, tagged

from ..hooks import post_init_hook


@tagged("post_install", "-at_install")
class TestTranslations(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["res.lang"]._activate_lang("es_AR")
        cls.env.ref("base.module_account_usability_es")._update_translations("es_AR")
        post_init_hook(cls.env)
        cls.env.invalidate_all()

    def _name_es(self, xmlid, field="name"):
        return self.env.ref(xmlid).with_context(lang="es_AR")[field]

    def test_menu(self):
        self.assertEqual(self._name_es("account.menu_finance"), "Contabilidad")
        self.assertEqual(
            self.env.ref("account.menu_finance").with_context(lang="en_US").name,
            "Accounting",
        )

    def test_category(self):
        self.assertEqual(
            self._name_es("base.module_category_accounting_accounting"),
            "Contabilidad",
        )

    def test_module_shortdesc(self):
        self.assertEqual(
            self._name_es("base.module_account", "shortdesc"), "Contabilidad"
        )

    def test_settings_section(self):
        views = (
            self.env["res.config.settings"]
            .with_context(lang="es_AR")
            .get_views([(False, "form")])
        )
        arch = etree.fromstring(views["views"]["form"]["arch"])
        app = arch.xpath("//app[@name='account']")
        self.assertTrue(app)
        self.assertEqual(app[0].get("string"), "Contabilidad")
