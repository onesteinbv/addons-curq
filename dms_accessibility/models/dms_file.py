from odoo import models
from odoo.exceptions import AccessError


class DmsFile(models.Model):
    _inherit = "dms.file"

    def action_migrate(self, should_logging=True):
        if self and self.env.user.is_restricted_user() and not self.env.su:
            raise AccessError(self.env._("Restricted users cannot migrate DMS files."))
        return super().action_migrate(should_logging=should_logging)
