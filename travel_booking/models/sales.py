from odoo import models , fields

class sales(models.Model):
    _name = "sales.sales"
    
    sales_id = fields.Many2one("travel.packages")
    name = fields.Char(string="Name")
    password = fields.Integer(string="Password")
    age = fields.Integer(string="Age")
    