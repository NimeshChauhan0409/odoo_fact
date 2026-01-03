from odoo import models, fields, api, _
from odoo.exceptions import UserError
import logging
_logger = logging.getLogger(__name__)

class ApprovalRequest(models.Model):
    _inherit = 'approval.request'

    request_status = fields.Selection([
        ('new', 'New'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
    ], string='Status', default='submitted')

    approval_user_ids = fields.Many2many(
        'res.users',
        'approval_request_res_users_rel',
        'request_id',
        'user_id',
        string="Approved By Users"
    )

    approval_count = fields.Integer(
        string="Approval Count",
        compute="_compute_approval_count",
        store=True
    )

    approval_minimum = fields.Integer(string="Minimum Approval", default=1)
    employee_id = fields.Many2one('hr.employee', string="Related Employee")
    partner_id = fields.Many2one('res.partner', string="Related Contact")



    @api.depends('approval_user_ids')
    def _compute_approval_count(self):
        for rec in self:
            rec.approval_count = len(rec.approval_user_ids)


    # def action_approve(self):
    #     res = super().action_approve()

    #     for request in self:
    #         if not request.name or not request.name.startswith("Approval for Contact:"):
    #             continue

    #         name_clean = request.name.replace("Approval for Contact:", "").strip().lower()

    #         partner = self.env['res.partner'].search([
    #             ('contact_approval_status_request', 'in', ['pending', 'first_approved']),
    #             ('active', '=', False),
    #         ])

    #         partner = partner.filtered(lambda p: p.name.strip().lower() == name_clean)

    #         if not partner:
    #             _logger.warning(f"❌ No matching contact found for request: {request.name}")
    #             continue

    #         partner = partner[0]

    #         # Add current user to approval list
    #         if self.env.user not in request.approval_user_ids:
    #             request.approval_user_ids = [(4, self.env.user.id)]


    #         required_approvers = [approver for approver in request.approvers if approver.is_required]

    #         # If more than one approver is marked as required, handle the logic
    #         if len(required_approvers) != 1:
    #             # Ensure only the first approver is marked as 'Required'
    #             raise ValueError("Exactly one approvers must be marked as 'Required'")


    #         approval_count = len(request.approval_user_ids)
        
    #         Approval logic
    #         if approval_count == 1:
    #             partner.contact_approval_status_request = 'first_approved'
    #             partner.active = True  # Keep archived
    #             request.request_status = 'submitted' 
    #         elif approval_count >= 2:
    #             partner.contact_approval_status_request = 'approved'
    #             partner.active = True  # Show in contact list
    #             request.request_status = "approved"

    #     return res

    def action_approve(self):
        res = super().action_approve()

        for request in self:
            if self.env.user not in request.approval_user_ids:
                request.approval_user_ids = [(4, self.env.user.id)]

            current_approvals = len(request.approval_user_ids)
            min_required = request.approval_minimum or 1
            print("required:{min_required}")


            if request.partner_id and request.name and request.name.startswith("Approval for Contact:"):
                partner = request.partner_id
                print("=====approvals_contact===")

                if current_approvals < min_required:
                    request.request_status = 'submitted'
                    partner.active = True
                    print("<<<<<approved_request>>>>>")
                else:
                    partner.contact_approval_status_request = 'approved'
                    partner.active = True
                    request.request_status = 'approved'
                    print("=====approvals_status")

            # EMPLOYEE APPROVAL
            elif request.employee_id:
                employee = request.employee_id

                if current_approvals < min_required:
                    request.request_status = 'submitted'
                    employee.active = True
                else:
                    employee.approval_status_request = 'approved'
                    employee.active = True
                    request.request_status = 'approved'

        return res
