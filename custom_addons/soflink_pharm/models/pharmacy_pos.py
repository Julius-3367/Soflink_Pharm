# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PharmacyPOS(models.Model):
    _name = 'pharmacy.pos'
    _description = 'Pharmacy POS Transaction'
    _inherit = ['mail.thread']
    
    name = fields.Char(string='Transaction #', required=True, copy=False, readonly=True, 
                       default=lambda self: _('New'), index=True)
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', required=True)
    prescription_id = fields.Many2one('pharmacy.prescription', string='Prescription')
    
    transaction_date = fields.Datetime(string='Transaction Date', required=True, default=fields.Datetime.now)
    
    subtotal = fields.Monetary(string='Subtotal', compute='_compute_amounts', store=True, currency_field='currency_id')
    discount = fields.Monetary(string='Discount', currency_field='currency_id')
    tax = fields.Monetary(string='Tax', currency_field='currency_id')
    insurance_covered = fields.Monetary(string='Insurance Covered', currency_field='currency_id')
    total = fields.Monetary(string='Total', compute='_compute_amounts', store=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    payment_ids = fields.One2many('pharmacy.payment', 'invoice_id', string='Payments')
    
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True, tracking=True)
    
    cashier_id = fields.Many2one('res.users', string='Cashier', default=lambda self: self.env.user)
    
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('pharmacy.pos') or _('New')
        return super(PharmacyPOS, self).create(vals)
    
    @api.depends('prescription_id', 'discount', 'tax', 'insurance_covered')
    def _compute_amounts(self):
        for record in self:
            if record.prescription_id:
                record.subtotal = record.prescription_id.total_amount
                record.total = record.subtotal - record.discount + record.tax - record.insurance_covered
            else:
                record.subtotal = 0
                record.total = 0
