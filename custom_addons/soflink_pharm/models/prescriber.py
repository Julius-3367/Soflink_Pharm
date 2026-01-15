# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class PharmacyPrescriber(models.Model):
    _name = 'pharmacy.prescriber'
    _description = 'Healthcare Provider/Prescriber'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'full_name'
    
    # Identification
    prescriber_id = fields.Char(
        string='Prescriber ID',
        required=True,
        copy=False,
        readonly=True,
        index=True,
        default=lambda self: _('New')
    )
    full_name = fields.Char(
        string='Full Name',
        required=True,
        tracking=True
    )
    license_number = fields.Char(
        string='License Number',
        required=True,
        index=True,
        tracking=True
    )
    dea_number = fields.Char(
        string='DEA Number',
        help='Drug Enforcement Administration number for controlled substances',
        tracking=True
    )
    
    # Professional Details
    specialty = fields.Char(
        string='Specialty/Qualification',
        tracking=True
    )
    practice_name = fields.Char(
        string='Practice/Clinic Name',
        tracking=True
    )
    
    # Contact Information
    phone = fields.Char(
        string='Phone Number',
        required=True,
        tracking=True
    )
    email = fields.Char(
        string='Email',
        tracking=True
    )
    address = fields.Text(
        string='Address',
        tracking=True
    )
    
    # Status
    is_active = fields.Boolean(
        string='Active',
        default=True,
        tracking=True
    )
    status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended')
    ], string='Status', default='active', required=True, tracking=True)
    
    # Statistics
    prescription_ids = fields.One2many(
        'pharmacy.prescription',
        'prescriber_id',
        string='Prescriptions'
    )
    prescription_count = fields.Integer(
        string='Total Prescriptions',
        compute='_compute_prescription_count'
    )
    
    # Additional Information
    notes = fields.Text(
        string='Notes'
    )
    
    _sql_constraints = [
        ('license_number_unique', 'UNIQUE(license_number)', 
         'License number must be unique!'),
    ]
    
    @api.model
    def create(self, vals):
        if vals.get('prescriber_id', _('New')) == _('New'):
            vals['prescriber_id'] = self.env['ir.sequence'].next_by_code(
                'pharmacy.prescriber') or _('New')
        return super(PharmacyPrescriber, self).create(vals)
    
    @api.depends('prescription_ids')
    def _compute_prescription_count(self):
        for record in self:
            record.prescription_count = len(record.prescription_ids)
    
    @api.depends('status')
    def _compute_is_active(self):
        for record in self:
            record.is_active = record.status == 'active'
    
    def action_view_prescriptions(self):
        """View prescriptions by this prescriber"""
        self.ensure_one()
        return {
            'name': _('Prescriber Prescriptions'),
            'type': 'ir.actions.act_window',
            'res_model': 'pharmacy.prescription',
            'view_mode': 'tree,form',
            'domain': [('prescriber_id', '=', self.id)],
            'context': {'default_prescriber_id': self.id}
        }
    
    @api.model
    def name_search(self, name='', args=None, operator='ilike', limit=100):
        """Enhanced search by prescriber ID, name, or license number"""
        args = args or []
        domain = []
        if name:
            domain = ['|', '|',
                     ('prescriber_id', operator, name),
                     ('full_name', operator, name),
                     ('license_number', operator, name)]
        return self.search(domain + args, limit=limit).name_get()
