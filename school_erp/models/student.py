from odoo import models, fields

class Students(models.Model):
    _name = "student.student"
    _description = "student form"
    
    name = fields.Char(string="enter your name")
    age = fields.Integer(string="enter your age")
    gender = fields.Char(string="enter your gender")
    DOB = fields.Date(string="enter your DOB")
    email = fields.Char(string="enter your email")
    contact = fields.Integer(string="enter your contact")
    course = fields.Char(string="enter your course")
    admission_date = fields.Date(string="enter your admission_date")
    identity = fields.Integer(string="enter your identity")
    blood_group = fields.Char(string="enter your blood group")
    section = fields.Char(string="enter your section")
    scholarship_eligible = fields.Integer(string="enter your scholarship eligible")
    school_ids = fields.One2many("school.school", "student_id", string="School")
    # school_line_ids = fields.One2many("line.line", "school_line_id")
    
    
    
    
# class line(models.Model):
#     _name = "line.line"
    
#     school_line_id = fields.Many2one("school.school")
#     name = fields.Char(string="name") 
    
    
class school(models.Model):
    _name = "school.school"
    
    student_id = fields.Many2one("student.student",string="Student")
    name = fields.Char(string="Name")
    address = fields.Char(string="Address")
    
    
    
