from odoo import models


class DmsAccessGroup(models.Model):
    _name = "dms.access.group"
    _inherit = ["dms.access.group", "container.restrict.mixin"]
