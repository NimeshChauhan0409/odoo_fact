from odoo import models, _
from odoo.exceptions import UserError

class DefaultPassword(models.Model):
    _inherit = "res.users"

    def action_default_password(self):
        for employee in self:
            if employee.work_phone:
                employee.write({'password': employee.work_phone})
            else:
                raise UserError(f"employee {employee.name} has no phone number to set as password.")