# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import re


class PharmacyPatient(models.Model):
    _name = 'pharmacy.patient'
    _description = 'Pharmacy Patient'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'full_name'
    
    # Patient Identification
    patient_id = fields.Char(
        string='Patient ID',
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
    date_of_birth = fields.Date(
        string='Date of Birth',
        required=True,
        tracking=True
    )
    age = fields.Integer(
        string='Age',
        compute='_compute_age',
        store=True
    )
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender', required=True, tracking=True)
    
    id_number = fields.Char(
        string='ID/Passport Number',
        required=True,
        index=True,
        tracking=True
    )
    
    # Contact Information
    phone = fields.Char(
        string='Phone Number',
        required=True,
        index=True,
        tracking=True
    )
    phone_alternate = fields.Char(
        string='Alternate Phone',
        tracking=True
    )
    email = fields.Char(
        string='Email',
        tracking=True
    )
    address = fields.Text(
        string='Physical Address',
        tracking=True
    )
    
    # Emergency Contact
    emergency_contact_name = fields.Char(
        string='Emergency Contact Name',
        tracking=True
    )
    emergency_contact_relationship = fields.Char(
        string='Relationship',
        tracking=True
    )
    emergency_contact_phone = fields.Char(
        string='Emergency Phone',
        tracking=True
    )
    
    # Insurance Information
    insurance_plan_id = fields.Many2one(
        'pharmacy.insurance.plan',
        string='Insurance Plan',
        tracking=True
    )
    insurance_provider_id = fields.Many2one(
        'pharmacy.insurance.provider',
        string='Insurance Provider',
        related='insurance_plan_id.provider_id',
        store=True,
        readonly=True
    )
    policy_number = fields.Char(
        string='Policy Number',
        tracking=True
    )
    group_number = fields.Char(
        string='Group Number',
        tracking=True
    )
    insurance_status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('expired', 'Expired')
    ], string='Insurance Status', default='inactive', compute='_compute_insurance_status', store=True)
    
    # Medical History
    allergies = fields.Text(
        string='Drug Allergies',
        tracking=True,
        help='List all known drug allergies'
    )
    has_allergies = fields.Boolean(
        string='Has Allergies',
        compute='_compute_has_allergies',
        store=True
    )
    chronic_conditions = fields.Text(
        string='Chronic Conditions',
        tracking=True
    )
    adverse_reactions = fields.Text(
        string='Previous Adverse Drug Reactions',
        tracking=True
    )
    
    # Additional Information
    photograph = fields.Image(
        string='Patient Photo',
        max_width=200,
        max_height=200
    )
    notes = fields.Text(
        string='Additional Notes'
    )
    
    # Relationships
    prescription_ids = fields.One2many(
        'pharmacy.prescription',
        'patient_id',
        string='Prescriptions'
    )
    tracking_ids = fields.One2many(
        'pharmacy.patient.tracking',
        'patient_id',
        string='Journey Tracking'
    )
    invoice_ids = fields.One2many(
        'account.move',
        'patient_id',
        string='Invoices'
    )
    
    # Computed Fields
    prescription_count = fields.Integer(
        string='Total Prescriptions',
        compute='_compute_prescription_count'
    )
    current_status = fields.Selection(
        related='tracking_ids.status',
        string='Current Status',
        store=True
    )
    
    # Status and Activity
    active = fields.Boolean(
        string='Active',
        default=True,
        tracking=True
    )
    registration_date = fields.Datetime(
        string='Registration Date',
        default=fields.Datetime.now,
        readonly=True
    )
    last_visit = fields.Datetime(
        string='Last Visit',
        compute='_compute_last_visit',
        store=True
    )
    
    _sql_constraints = [
        ('id_number_unique', 'UNIQUE(id_number)', 'ID/Passport number must be unique!'),
        ('phone_unique', 'UNIQUE(phone)', 'Phone number must be unique!'),
    ]
    
    @api.model
    def create(self, vals):
        if vals.get('patient_id', _('New')) == _('New'):
            vals['patient_id'] = self.env['ir.sequence'].next_by_code('pharmacy.patient') or _('New')
        
        # Create initial tracking record
        patient = super(PharmacyPatient, self).create(vals)
        self.env['pharmacy.patient.tracking'].create({
            'patient_id': patient.id,
            'status': 'registered',
            'timestamp': fields.Datetime.now(),
            'user_id': self.env.user.id,
            'notes': 'Patient registered in system'
        })
        return patient
    
    @api.depends('date_of_birth')
    def _compute_age(self):
        for record in self:
            if record.date_of_birth:
                today = fields.Date.today()
                record.age = today.year - record.date_of_birth.year - (
                    (today.month, today.day) < (record.date_of_birth.month, record.date_of_birth.day)
                )
            else:
                record.age = 0
    
    @api.depends('allergies')
    def _compute_has_allergies(self):
        for record in self:
            record.has_allergies = bool(record.allergies and record.allergies.strip())
    
    @api.depends('insurance_plan_id', 'insurance_plan_id.status')
    def _compute_insurance_status(self):
        for record in self:
            if record.insurance_plan_id and record.insurance_plan_id.status == 'active':
                record.insurance_status = 'active'
            elif record.insurance_plan_id:
                record.insurance_status = 'inactive'
            else:
                record.insurance_status = 'inactive'
    
    @api.depends('prescription_ids')
    def _compute_prescription_count(self):
        for record in self:
            record.prescription_count = len(record.prescription_ids)
    
    @api.depends('tracking_ids', 'tracking_ids.timestamp')
    def _compute_last_visit(self):
        for record in self:
            if record.tracking_ids:
                record.last_visit = max(record.tracking_ids.mapped('timestamp'))
            else:
                record.last_visit = record.registration_date
    
    @api.constrains('phone', 'email')
    def _check_contact_info(self):
        for record in self:
            if record.phone:
                # Basic phone validation
                phone_pattern = re.compile(r'^\+?[\d\s\-()]+$')
                if not phone_pattern.match(record.phone):
                    raise ValidationError(_('Invalid phone number format!'))
            
            if record.email:
                # Basic email validation
                email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
                if not email_pattern.match(record.email):
                    raise ValidationError(_('Invalid email format!'))
    
    @api.constrains('date_of_birth')
    def _check_date_of_birth(self):
        for record in self:
            if record.date_of_birth and record.date_of_birth > fields.Date.today():
                raise ValidationError(_('Date of birth cannot be in the future!'))
    
    def action_view_prescriptions(self):
        """Open list of patient prescriptions"""
        self.ensure_one()
        return {
            'name': _('Patient Prescriptions'),
            'type': 'ir.actions.act_window',
            'res_model': 'pharmacy.prescription',
            'view_mode': 'tree,form',
            'domain': [('patient_id', '=', self.id)],
            'context': {'default_patient_id': self.id}
        }
    
    def action_view_tracking(self):
        """Open patient journey tracking"""
        self.ensure_one()
        return {
            'name': _('Patient Journey'),
            'type': 'ir.actions.act_window',
            'res_model': 'pharmacy.patient.tracking',
            'view_mode': 'tree,form',
            'domain': [('patient_id', '=', self.id)],
            'context': {'default_patient_id': self.id}
        }
    
    @api.model
    def name_search(self, name='', args=None, operator='ilike', limit=100):
        """Enhanced search by patient ID, name, phone, or ID number"""
        args = args or []
        domain = []
        if name:
            domain = ['|', '|', '|',
                     ('patient_id', operator, name),
                     ('full_name', operator, name),
                     ('phone', operator, name),
                     ('id_number', operator, name)]
        return self.search(domain + args, limit=limit).name_get()
