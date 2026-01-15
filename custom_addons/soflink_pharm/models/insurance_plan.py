# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PharmacyInsurancePlan(models.Model):
    _name = 'pharmacy.insurance.plan'
    _description = 'Insurance Plan'
    _inherit = ['mail.thread']
    
    name = fields.Char(string='Plan Name', required=True, tracking=True)
    code = fields.Char(string='Plan Code', required=True, tracking=True)
    provider_id = fields.Many2one('pharmacy.insurance.provider', string='Provider', required=True, tracking=True)
    coverage_type = fields.Selection([
        ('full', 'Full Coverage'),
        ('partial', 'Partial Coverage')
    ], string='Coverage Type', default='partial', tracking=True)
    copay_amount = fields.Monetary(string='Copay Amount', currency_field='currency_id')
    deductible = fields.Monetary(string='Deductible', currency_field='currency_id')
    coverage_percentage = fields.Float(string='Coverage %', default=80.0)
    effective_date = fields.Date(string='Effective Date', tracking=True)
    expiry_date = fields.Date(string='Expiry Date', tracking=True)
    status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive')
    ], string='Status', default='active', required=True, tracking=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    formulary_ids = fields.Many2many('product.product', string='Formulary (Covered Drugs)')
    
    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'Plan code must be unique!'),
    ]
