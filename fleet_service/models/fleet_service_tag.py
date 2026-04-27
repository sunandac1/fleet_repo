from odoo import models, fields

class FleetServiceTag(models.Model):
    _name = 'fleet.service.tag'
    _description = 'Service Tag'
    
    name = fields.Char(string='Name', required=True)
    color = fields.Integer()
