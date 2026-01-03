from odoo import models, fields

class Travelpackage(models.Model):
    _name = "travel.packages"
    _description = "Travel Package"
    
    name = fields.Char(string="First name")
    lname = fields.Char(string="Last name")
    destination = fields.Char(string="Destination")
    price = fields.Integer(string="Price")
    duration = fields.Char(string="Duration")
    image = fields.Binary(string="Image")
    email = fields.Char(string="Email")
    contact = fields.Char(string="Contact")
    transport_mode = fields.Char(string="Transport Mode")
    budget = fields.Char(string="Budget")
    sales_person_id = fields.Many2one("sales.sales",string="sales person")
    payment_terms = fields.Char(string="Payment Terms")
    payment_method = fields.Char(string="Payment Method")
    implemented_by = fields.Char(string="Implemented By")
    buyer = fields.Char(string="Buyer")
    receipt_reminder = fields.Char(string="Receipt Reminder")
    sales = fields.Char(string="Sales")
    purchase = fields.Char(string="Purchase")
    delivery_method = fields.Char(string="Delivery Method")
    packages_ids = fields.One2many("package.package", "book_id")
    booking_ids = fields.One2many("travel.booking", "package_id")   
    
    
class packages(models.Model):
    _name = "package.package"
    
    book_id = fields.Many2one("travel.packages", string="Booking")
    travel_id = fields.Many2one("travel.booking", string="Traveling")
    name = fields.Char(string="Name")
    destination = fields.Char(string="Destination")
    duration = fields.Char(string="Duration")
    charges = fields.Char(string="Charges")
    
class customer(models.Model):
    _name = "travel.booking"
    
    package_id = fields.Many2one("travel.packages", string="Travel Package")
    name = fields.Char(string="Name")
    destination = fields.Char(string="Destination")
    duration = fields.Char(string="Duration")
    charges_id = fields.Many2one("sales.sales",string="Charges")
    image = fields.Binary(string="image")
    sign = fields.Binary(string="Sign")
    date_time = fields.Datetime(string="Date And Time")
    multiline = fields.Text(string="Multilines")
    decimal = fields.Float(string="Decimal")
    html = fields.Html(string="html")
    gender = fields.Selection([
        ('male','Male'),
        ('female','Female'),
        ('other','Other'),
    ], string="gender")
    country_id= fields.Many2many("res.country", string='Country')

