from odoo import models, api
from odoo.exceptions import ValidationError

class SalesDeliveryValidation(models.Model):
    _inherit = "stock.move"

    @api.constrains('product_uom_qty')
    def _check_quantity(self):
        for record in self:
            # Use the correct field based on your debugging
            done_qty = getattr(record, 'quantity_done', 0.0)
            if done_qty > record.product_uom_qty:
                raise ValidationError("Quantity done cannot be greater than planned quantity.")
