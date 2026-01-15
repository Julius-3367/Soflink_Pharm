# -*- coding: utf-8 -*-
from odoo import models, fields

class InsuranceVerificationWizard(models.TransientModel):
    _name = 'insurance.verification.wizard'
    _description = 'Insurance Verification Wizard'
    
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', required=True)
    insurance_provider_id = fields.Many2one('pharmacy.insurance.provider', string='Provider')
    policy_number = fields.Char(string='Policy Number')
    status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('expired', 'Expired')
    ], string='Status', default='active')
    
    def action_verify(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window_close'}
