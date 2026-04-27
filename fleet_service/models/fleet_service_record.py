from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError

class FleetServiceRecord(models.Model):
    _name = 'fleet.service.record'
    _description = 'Fleet Service Record'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    
    name = fields.Char(default='New', required=True, copy=False)
    vehicle_id = fields.Many2one('fleet.vehicle', ondelete='restrict', required=True)
    technician_id = fields.Many2one('res.users')
    service_date = fields.Date(default=fields.Date.context_today, required=True)
    service_type = fields.Selection([('oil_change', 'Oil Change'), ('tyre', 'Tyre'), ('brake', 'Brake'), ('engine', 'Engine'), ('general', 'General'),])
    cost = fields.Float(default=0.0, digits=(10,2))
    state = fields.Selection([('draft', 'Draft'), ('in_progress', 'In Progress'), ('done', 'Done'), ('cancelled', 'Cancelled')], default='draft', tracking=True)
    notes = fields.Text()
    tag_ids = fields.Many2many('fleet.service.tag')
    service_line_ids = fields.One2many('fleet.service.line', 'fleet_service_id')
    total_lines_cost = fields.Float(compute='_compute_total_lines_cost', store=True)
    is_expensive = fields.Boolean(compute='_compute_is_expensive', store=True)
    duration_days = fields.Integer(compute='_compute_duration_days', store=True)


    _sql_contraints = [('unique_name_vehicle', 'unique(name, vehicle_id)'),
    'A service record with this reference already exists for this vehicle.']


    @api.model
    def create(self,vals):
        if vals.get('name') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('fleet.service.seq') or 'New'
        return super().create(vals)

    def write(self, vals):
        for rec in self:
            if rec.state == 'done' and ('cost' in vals or 'service_date' in vals):
                raise UserError('Completed service records cannot be modified')
        return super().write(vals)

    @api.constrains('cost', 'service_line_ids.unit_price')
    def _check_cost(self):
        for rec in self:
            if rec.cost < 0:
                raise ValidationError('Service cost cannot be negative')
            for line in rec.service_line_ids:
                if line.unit_price < 0:
                    raise ValidationError('Unit price cannot be negative.')

    @api.onchange('service_type')
    def _onchange_service_type(self):
        mapping = {'oil_change': 500, 'tyre': 1500, 'brake': 2000, 'engine': 8000}
        if self.service_type in mapping:
            self.cost = mapping[self.service_type]
            return {'warning': {'title':'Warning','message':'Default cost applied. Please verify before saving.'}}

    def action_start(self):
        for rec in self:
            if rec.state == 'draft':
                rec.state = 'in_progress'

    def action_done(self):
        for rec in self:
            if rec.state == 'in_progress':
                rec.state = 'done'

    def action_cancel(self):
        for rec in self:
            if rec.state in ['draft','in_progress']:
                rec.state = 'cancelled'

    def action_reset_draft(self):
        for rec in self:
            if rec.state == 'cancelled':
                rec.state = 'draft'