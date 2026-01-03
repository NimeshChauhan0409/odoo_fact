from odoo import models, fields, api
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)

class EmployeeOutDoor(models.Model):
    _name = "employee.outdoor"
    _description = "Employee Outdoor Work Request"

    # 📌 Employee Code (readonly)
    employee_code = fields.Char(string="Employee Code", readonly=True)

    # 📌 Employee Name - auto-filled with current user's employee_id
    employee_name_id = fields.Many2one(
        "hr.employee",
        string="Employee Name",
        default=lambda self: self.env.user.employee_id.id,  # ✅ Auto-fill with current employee
        readonly=True,
    )

    # 📌 Work Schedule (if needed)
    work_schedule_id = fields.Many2one("resource.calendar", string="Working Schedule")

    # 📌 Start & End Date of Outdoor Work
    start_date = fields.Datetime(string="Start Date")
    end_date = fields.Datetime(string="End Date")

    # 🔄 Auto-set employee_code when employee is selected
    @api.onchange('employee_name_id')
    def _onchange_employee_name(self):
        if self.employee_name_id:
            self.employee_code = self.employee_name_id.identification_id or str(self.employee_name_id.id)

    # 📤 Submit request and notify manager
    def submit_request(self):
        manager = self.employee_name_id.parent_id
        manager_user = manager.user_id if manager else False

        # ✅ Fallback to log
        _logger.info("Submitting outdoor request for employee: %s", self.employee_name_id.name)

        message_body = (
            f"<b>{self.employee_name_id.name}</b> submitted an outdoor work request:<br/>"
            f"<ul>"
            f"<li><b>From:</b> {self.start_date}</li>"
            f"<li><b>To:</b> {self.end_date}</li>"
            f"</ul>"
        )

        # ✅ Send message to manager in Discuss
        if manager_user and manager_user.partner_id:
            self.env['mail.message'].create({
                'author_id': self.env.user.partner_id.id,
                'model': 'res.users',
                'res_id': manager_user.id,
                'message_type': 'notification',
                'body': message_body,
                'subtype_id': self.env.ref('mail.mt_comment').id,
                'partner_ids': [(4, manager_user.partner_id.id)],
            })
            _logger.info("Notification sent to manager: %s", manager_user.name)
        else:
            _logger.warning("Manager not found or no linked user/partner.")

        # ✅ Display success popup to current user
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Request Submitted',
                'message': 'Your outdoor work request has been sent to your Manager via Discuss.',
                'type': 'success',
                'sticky': False,
            }
        }
