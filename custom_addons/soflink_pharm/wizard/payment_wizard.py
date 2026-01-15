# -*- coding: utf-8 -*-
from odoo import models, fields

class PaymentWizard(models.TransientModel):
    _name = 'payment.wizard'
    _description = 'Payment Processing Wizard'
    
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', required=True)
    amount = fields.Monetary(string='Amount', required=True, currency_field='currency_id')
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('mpesa', 'M-Pesa'),
        ('card', 'Card'),
        ('insurance', 'Insurance')
    ], string='Payment Method', required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    def action_process_payment(self):
        self.ensure_one()
        self.env['pharmacy.payment'].create({
            'patient_id': self.patient_id.id,
            'total_amount': self.amount,
            'payment_method': self.payment_method,
            'status': 'completed'
        })
        return {'type': 'ir.actions.act_window_close'}
