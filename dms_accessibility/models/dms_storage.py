from odoo import models


class DmsStorage(models.Model):
    _name = "dms.storage"
    _inherit = ["dms.storage", "container.restrict.mixin"]

    def action_storage_migrate(self):
        self._check_restrict()
        return super().action_storage_migrate()
