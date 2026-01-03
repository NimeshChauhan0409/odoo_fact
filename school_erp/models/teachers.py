from odoo import models, fields

class Teachers(models.Model):
    _name = "teachers.staff"
    _description = "Teachers Staff"

    name = fields.Char(string="Name", required=True)
    age = fields.Char(string="Age", required=True)
    dob = fields.Date(string="Date of Birth", required=True)
    
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender', required=True)
    
    contact = fields.Char(string="enter your number here", required=True)
    email = fields.Char(string="enter your email address here", required=True)
    marital_status = fields.Char(string="Marital Status", required=True)
    experience = fields.Integer(string="How Many Experience", required=True)
    subject = fields.Char(string="allocated subject", required=True)
    classes = fields.Integer(string="allocated classes", required=False)
    address = fields.Char(string="enter your add", required=True)
    street = fields.Char(string="street")
    street1 = fields.Char(string="street1")
    city = fields.Char(string="city")
    state = fields.Char(string="state")
    country = fields.Char(string="country")
    
    
