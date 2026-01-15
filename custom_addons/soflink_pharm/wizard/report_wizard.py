# -*- coding: utf-8 -*-
from odoo import models, fields

class ReportWizard(models.TransientModel):
    _name = 'report.wizard'
    _description = 'Report Generation Wizard'
    
    date_from = fields.Date(string='From Date', required=True, default=fields.Date.today)
    date_to = fields.Date(string='To Date', required=True, default=fields.Date.today)
    report_type = fields.Selection([
        ('daily_sales', 'Daily Sales'),
        ('prescriptions', 'Prescriptions'),
        ('insurance', 'Insurance Claims'),
        ('payments', 'Payments')
    ], string='Report Type', required=True)
    
    def action_generate_report(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window_close'}
