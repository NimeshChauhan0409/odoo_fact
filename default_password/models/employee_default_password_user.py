# -*- coding: utf-8 -*-
from odoo import models, _, fields, api
from odoo.exceptions import UserError, AccessError


class EmployeeUserPassword(models.Model):
    _inherit = "hr.employee"

    parent_id = fields.Many2one(
        'hr.employee',
        string='Manager',
        help="The employee's direct manager."
    )

    can_edit = fields.Boolean(compute='_compute_can_edit', store=False)
    is_system = fields.Boolean(compute="_compute_is_system", store=False)

    def action_user_default_password(self):
        try:
            employee_group = self.env.ref('default_password.group_employee_self_user', raise_if_not_found=True)
            internal_group = self.env.ref('base.group_user', raise_if_not_found=True)
            officer_group = self.env.ref('default_password.group_officer_manage_attendances_attendance', raise_if_not_found=False)
            manager_gourp_manager =  self.env.ref('default_password.group_employee_manager',raise_if_not_found=False)
        except ValueError as e:
            raise UserError(_("One or more groups could not be found: %s") % str(e))

        for employee in self:
            if not employee.work_phone:
                raise UserError(_("Employee %s has no work phone number.") % employee.name)

            email = employee.work_email or (employee.name.lower().replace(" ", "") + "@example.com")

            user_vals = {
                'name': employee.name,
                'login': email,
                'email': email,
                'company_id': employee.company_id.id if employee.company_id else False,
                'password': employee.work_phone,
                'share': False,
            }

            if not employee.user_id:
                # ✅ Create new user
                new_user = self.env['res.users'].sudo().create(user_vals)
                new_user.sudo().write({
                    'groups_id': [(6, 0, [employee_group.id, internal_group.id, officer_group.id, manager_gourp_manager.id])]
                })
                employee.sudo().write({'user_id': new_user.id})
            else:
                # ✅ Update existing user
                user = employee.user_id.sudo()
                user.write({
                    'password': employee.work_phone,
                    'share': False,
                    'groups_id': [(6, 0, [employee_group.id, internal_group.id, officer_group.id, manager_gourp_manager.id])]
                })


    @api.depends_context('uid')
    def _compute_is_system(self):
        for rec in self:
            rec.is_system = self.env.user._is_system() or self.env.user.has_group('hr.group_hr_user')


    @api.depends_context('uid')
    def _compute_can_edit(self):
        """Determine if the user can edit this employee record."""
        param_edit_self = self.env['ir.config_parameter'].sudo().get_param('hr.hr_employee_self_edit')
        for rec in self:
            user = self.env.user
            # ✅ HR users and system users can always edit
            if user.has_group('hr.group_hr_user') or user._is_system():
                rec.can_edit = True
            # ✅ Manager can edit related employee
            elif rec.parent_id and rec.parent_id.user_id == user:
                rec.can_edit = True
            # ✅ Employee can edit own record if setting allows
            elif param_edit_self and rec.user_id == user:
                rec.can_edit = True
            else:
                rec.can_edit = False

    # -----------------------------
    # Override write method to enforce rules
    # -----------------------------
    def write(self, vals):
        user = self.env.user
        can_edit_self = (
            self.env['ir.config_parameter'].sudo().get_param('hr.hr_employee_self_edit')
            or user.has_group('hr.group_hr_user')
        )

        for rec in self:
            # HR or System can edit all
            if user.has_group('hr.group_hr_user') or user._is_system():
                continue

            # ✅ Manager can edit their related employees
            if rec.parent_id and rec.parent_id.user_id == user:
                continue

            # ✅ Employee can edit own record if allowed
            if can_edit_self and rec.user_id == user:
                continue

            # ❌ Otherwise raise access error
            raise AccessError(
                _("You are not allowed to edit this employee record. "
                  "Only HR officers or the employee's manager can update this information.")
            )

        return super(EmployeeUserPassword, self).write(vals)


