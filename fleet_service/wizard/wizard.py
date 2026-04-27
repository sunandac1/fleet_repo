from odoo import models, fields

class FleetRescheduleWizard(models.TransientModel):
    _name = 'fleet.reschedule.wizard'
    _description = 'Reschedule Services'

    service_ids = fields.Many2many(
        'fleet.service.record',
        string='Records to Reschedule',
        required=True
    )
    new_date = fields.Date(string='New Service Date', required=True)
    new_cost = fields.Float(string='Updated Cost')
    reason = fields.Text(string='Reason for Rescheduling', required=True)

    def confirm(self):
        for rec in self.service_ids:
            old_date = rec.service_date

            rec.service_date = self.new_date

            if self.new_cost > 0:
                rec.cost = self.new_cost

            rec.message_post(
                body=f"Rescheduled from {old_date} to {self.new_date}. Reason: {self.reason}"
            )

        return {
            'type': 'ir.actions.act_window',
            'name': 'Service Records',
            'res_model': 'fleet.service.record',
            'view_mode': 'tree,kanban,form',
        }