from odoo import models , fields

class hiking(models.Model):
    _name = "trekking.trekking"
    
    name = fields.Char(string="Name")
    trekk_area_id = fields.Many2many(
        "state.state",            # related model
        "trekking_state_rel",     # relation table name
        "trekking_id",            # this model's column in relation table
        "state_id",               # related model's column in relation table
        string="Trekking Areas"
    )
    kms = fields.Integer(string="Kms")
    average = fields.Integer(string="Average")
    experience_level = fields.Char(string="Experience Level")
    blood_group = fields.Char(string="Blood Group")
    covid_19_certificate = fields.Char(string="COVID 19 Certificate")
    photo_video_consent = fields.Binary(string="Photo / Video Consent")
    
    
    
    
class state(models.Model):
    _name = "state.state"
    _rec_name = "state_name"
    
    trekking_ids = fields.Many2many(
        "trekking.trekking",      # related model
        "trekking_state_rel",     # relation table
        "state_id",               # this model's column in relation table
        "trekking_id",            # related model's column
        string="Trekking Routes"
    )
    state_name = fields.Char(string="State Name")