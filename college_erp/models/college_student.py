from odoo import models


class CustomModel(models.Model):
    _name = 'college.student'  # Must be a string
    _description = 'College Student'