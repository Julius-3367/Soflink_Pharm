# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PharmacyPayment(models.Model):
    _name = 'pharmacy.payment'
    _description = 'Pharmacy Payment'
    _inherit = ['mail.thread']
    _order = 'payment_date desc'
    
    name = fields.Char(string='Payment Reference', required=True, copy=False, readonly=True, 
                       default=lambda self: _('New'), index=True)
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', required=True)
    prescription_id = fields.Many2one('pharmacy.prescription', string='Prescription')
    invoice_id = fields.Many2one('account.move', string='Invoice')
    
    payment_date = fields.Datetime(string='Payment Date', required=True, default=fields.Datetime.now)
    total_amount = fields.Monetary(string='Total Amount', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('mpesa', 'M-Pesa'),
        ('card', 'Card'),
        ('insurance', 'Insurance')
    ], string='Payment Method', required=True)
    
    # Payment method specific fields
    mpesa_code = fields.Char(string='M-Pesa Transaction Code')
    mpesa_phone = fields.Char(string='M-Pesa Phone Number')
    card_number = fields.Char(string='Card Number (Last 4 Digits)')
    card_last4 = fields.Char(string='Card Last 4 Digits')
    card_type = fields.Char(string='Card Type')
    card_authorization = fields.Char(string='Card Authorization Code')
    authorization_code = fields.Char(string='Authorization Code')
    insurance_claim_id = fields.Many2one('pharmacy.insurance.claim', string='Insurance Claim')
    notes = fields.Text(string='Notes')
    
    status = fields.Selection([
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded')
    ], string='Status', default='pending', required=True, tracking=True)
    
    cashier_id = fields.Many2one('res.users', string='Cashier', default=lambda self: self.env.user)
    
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('pharmacy.payment') or _('New')
        return super(PharmacyPayment, self).create(vals)
    
    def action_confirm(self):
        """Confirm payment"""
        self.ensure_one()
        self.status = 'completed'
        self.message_post(body=_('Payment confirmed'))
        return True
