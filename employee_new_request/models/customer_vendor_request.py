from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class ResPartner(models.Model):
    _inherit = 'res.partner'

    contact_approval_status_request = fields.Selection([
        ('new', 'To Submit'),
        ('pending', 'Submitted'),
        ('approved', 'Approved'),
        ('refused', 'Refused'),
        ('cancel', 'Canceled'),
    ], string="Approval Status", default="pending") 

    active = fields.Boolean(default=True)  # Hide until approved
    approval_request_id = fields.Many2one('approval.request', string="Approval Request")

    @api.model
    def create(self, vals):
        vals['active'] = False  # Hide until fully approved
        contact = super().create(vals)

        contact.create_contact_approval_request()
        return contact

    def create_contact_approval_request(self):
        approval_category = self.env.ref(
            'employee_new_request.contact_approval_category',
            raise_if_not_found=False
        )
        if not approval_category:
            raise ValueError("Approval category 'contact_approval_category' not found.")

        for partner in self:
            label = "Contact"
            if partner.customer_rank > 0 and partner.supplier_rank > 0:
                label = "Customer & Vendor"
            elif partner.customer_rank > 0:
                label = "Customer"
            elif partner.supplier_rank > 0:
                label = "Vendor"

            request_vals = {
                'name': f"Approval for Contact: {label} {partner.name}",
                'request_owner_id': self.env.uid,
                'category_id': approval_category.id,
                'date_start': fields.Datetime.now(),
                'date_end': fields.Datetime.now(),
                'reason': f"New contact created: {partner.name}",
                'partner_id': partner.id,  # Link the partner directly
            }

            request = self.env['approval.request'].create(request_vals)
            partner.contact_approval_status_request = 'pending'
            partner.approval_request_id = request.id
            request.action_confirm()
            print("=======contact_message====")
