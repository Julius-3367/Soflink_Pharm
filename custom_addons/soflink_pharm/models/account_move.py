# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class AccountMove(models.Model):
    _inherit = 'account.move'
    
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', tracking=True)
    prescription_id = fields.Many2one('pharmacy.prescription', string='Prescription', tracking=True)
    insurance_claim_id = fields.Many2one('pharmacy.insurance.claim', string='Insurance Claim', tracking=True)
