from odoo import models, fields, api

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    approval_status_request = fields.Selection([
        ('new', 'To Submit'),
        ('pending', 'Submitted'),
        ('approved', 'Approved'),
        ('refused', 'Refused'),
        ('cancel', 'Canceled'),
    ], string="Approval Status", default="pending")

    active = fields.Boolean(default=False)

    @api.model
    def create(self, vals):
        vals['active'] = False  # Hide employee until approval
        employee = super().create(vals)
        employee.create_approval_request()
        return employee


    def create_approval_request(self):
        approval_category = self.env.ref('employee_new_request.employee_approval_category', raise_if_not_found=False)
        print('>>>>>>>>>>>>>>>raj>>>>')
        if not approval_category:
            raise ValueError("Approval category 'employee_approval_category' not found.")

        for emp in self:
            print("===submit===")
            request = self.env['approval.request'].create({
                'request_owner_id': self.env.user.id,
                'category_id': approval_category.id,
                'name': f"Approval for {emp.name}",
                # 'request_status': 'pending',
                'date_start': fields.Datetime.now(),
                'date_end': fields.Datetime.now(),
                'reason': f"New employee created: {emp.name}",
                'employee_id': emp.id,
            })
            print("=============approve======")


            request.action_confirm()
            # print(">>>>>method call approvels>>>>>>>")
   
    def action_approve_employee(self):
        for emp in self:
            emp.approval_status_request = 'approved'
            emp.active = True 
