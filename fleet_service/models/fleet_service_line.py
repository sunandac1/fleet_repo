from odoo import models, fields

class FleetServiceLine(models.Model):
    _name = 'fleet.service.line'
    
    fleet_service_id = fields.Many2one('fleet.service.record', required=True, ondelete='cascade')
    description = fields.Char(required=True)
    quantity = fields.Integer(default=1)
    unit_price = fields.Float(default=0.0)
    
