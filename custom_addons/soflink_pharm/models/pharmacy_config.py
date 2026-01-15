# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PharmacyConfig(models.Model):
    _name = 'pharmacy.config'
    _description = 'Pharmacy Configuration'
    
    name = fields.Char(string='Configuration Name', required=True)
    auto_generate_patient_id = fields.Boolean(string='Auto Generate Patient ID', default=True)
    require_prescription_verification = fields.Boolean(string='Require Prescription Verification', default=True)
    check_drug_interactions = fields.Boolean(string='Check Drug Interactions', default=True)
    enable_insurance = fields.Boolean(string='Enable Insurance Processing', default=True)
    enable_mpesa = fields.Boolean(string='Enable M-Pesa Payments', default=True)
    mpesa_shortcode = fields.Char(string='M-Pesa Shortcode')
    mpesa_consumer_key = fields.Char(string='M-Pesa Consumer Key')
    mpesa_consumer_secret = fields.Char(string='M-Pesa Consumer Secret')
