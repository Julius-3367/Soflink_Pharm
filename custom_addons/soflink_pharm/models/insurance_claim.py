# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class PharmacyInsuranceClaim(models.Model):
    _name = 'pharmacy.insurance.claim'
    _description = 'Insurance Claim'
    _inherit = ['mail.thread']
    _order = 'claim_date desc'
    
    claim_number = fields.Char(string='Claim Number', required=True, copy=False, readonly=True, 
                                default=lambda self: _('New'), index=True)
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', required=True, tracking=True)
    prescription_id = fields.Many2one('pharmacy.prescription', string='Prescription', required=True, tracking=True)
    insurance_provider_id = fields.Many2one('pharmacy.insurance.provider', string='Insurance Provider', 
                                           required=True, tracking=True)
    insurance_plan_id = fields.Many2one('pharmacy.insurance.plan', string='Insurance Plan', required=True, tracking=True)
    prescriber_id = fields.Many2one('pharmacy.prescriber', string='Prescriber', required=True)
    
    claim_date = fields.Date(string='Claim Date', required=True, default=fields.Date.today, tracking=True)
    service_date = fields.Date(string='Date of Service', default=fields.Date.today)
    
    total_amount = fields.Monetary(string='Total Amount', required=True, currency_field='currency_id')
    approved_amount = fields.Monetary(string='Approved Amount', currency_field='currency_id', tracking=True)
    patient_copay = fields.Monetary(string='Patient Copay', currency_field='currency_id', compute='_compute_patient_copay', store=True)
    paid_amount = fields.Monetary(string='Paid Amount', currency_field='currency_id', tracking=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    status = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('partially_approved', 'Partially Approved'),
        ('denied', 'Denied'),
        ('paid', 'Paid')
    ], string='Status', default='draft', required=True, tracking=True, index=True)
    
    denial_reason = fields.Text(string='Denial Reason')
    submission_date = fields.Datetime(string='Submission Date', readonly=True)
    approval_date = fields.Date(string='Approval Date', tracking=True)
    payment_date = fields.Date(string='Payment Date', tracking=True)
    payment_reference = fields.Char(string='Payment Reference')
    
    notes = fields.Text(string='Notes')
    
    @api.model
    def create(self, vals):
        if vals.get('claim_number', _('New')) == _('New'):
            vals['claim_number'] = self.env['ir.sequence'].next_by_code('pharmacy.insurance.claim') or _('New')
        return super(PharmacyInsuranceClaim, self).create(vals)
    
    @api.depends('total_amount', 'approved_amount', 'insurance_plan_id')
    def _compute_patient_copay(self):
        for record in self:
            if record.insurance_plan_id:
                copay = record.insurance_plan_id.copay_amount
                coverage_pct = record.insurance_plan_id.coverage_percentage / 100
                insurance_covers = record.total_amount * coverage_pct
                record.patient_copay = record.total_amount - insurance_covers + copay
            else:
                record.patient_copay = record.total_amount
    
    def action_submit(self):
        self.ensure_one()
        if self.status != 'draft':
            raise UserError(_('Only draft claims can be submitted!'))
        self.write({
            'status': 'submitted',
            'submission_date': fields.Datetime.now()
        })
        self.message_post(body=_('Claim submitted to %s') % self.insurance_provider_id.name)
    
    def action_approve(self):
        self.ensure_one()
        self.write({
            'status': 'approved',
            'approval_date': fields.Date.today(),
            'approved_amount': self.total_amount
        })
    
    def action_pay(self):
        self.ensure_one()
        if self.status not in ['approved', 'partially_approved']:
            raise UserError(_('Only approved claims can be marked as paid!'))
        self.write({
            'status': 'paid',
            'payment_date': fields.Date.today(),
            'paid_amount': self.approved_amount
        })


class AccountMove(models.Model):
    _inherit = 'account.move'
    
    patient_id = fields.Many2one('pharmacy.patient', string='Patient', tracking=True)
    prescription_id = fields.Many2one('pharmacy.prescription', string='Prescription', tracking=True)
    is_pharmacy_invoice = fields.Boolean(string='Pharmacy Invoice', default=False)
