from odoo import models, api
import logging

_logger = logging.getLogger(__name__)

class ApprovalRequest(models.Model):
    _inherit = 'approval.request'

    def action_approve(self):
        res = super().action_approve()

        for request in self:
            partner = request.partner_id

            if partner and partner.contact_approval_status_request == 'pending':
                partner.contact_approval_status_request = 'approved'
                partner.active = True
                _logger.info(f"✅ Contact approved and activated via partner_id: {partner.name}")
                continue

            # Fallback: Try to extract name from multiple possible labels
            name_prefixes = [
                "Approval for Contact: ",
                "Approval for Customer: ",
                "Approval for Vendor: ",
                "Approval for Customer & Vendor: "
            ]

            contact_name = None
            for prefix in name_prefixes:
                if request.name and request.name.startswith(prefix):
                    contact_name = request.name.replace(prefix, "").strip()
                    break

            if contact_name:
                contact = self.env['res.partner'].search([
                    ('name', '=', contact_name),
                    ('contact_approval_status_request', '=', 'pending'),
                    ('active', '=', False)
                ], limit=1)

                if contact:
                    contact.contact_approval_status_request = 'approved'
                    contact.active = True
                    _logger.info(f"✅ Contact approved and activated via name match: {contact.name}")
                else:
                    _logger.warning(f"⚠️ No matching contact found for approval request: {request.name}")
            else:
                _logger.warning(f"⚠️ Could not extract contact name from request name: {request.name}")

        return res
