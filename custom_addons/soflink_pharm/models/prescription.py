# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError


class PharmacyPrescription(models.Model):
    _name = 'pharmacy.prescription'
    _description = 'Pharmacy Prescription'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'prescription_number'
    _order = 'prescription_date desc'
    
    # Prescription Identification
    prescription_number = fields.Char(
        string='Prescription Number',
        required=True,
        copy=False,
        readonly=True,
        index=True,
        default=lambda self: _('New')
    )
    
    # Patient and Prescriber
    patient_id = fields.Many2one(
        'pharmacy.patient',
        string='Patient',
        required=True,
        tracking=True,
        index=True
    )
    prescriber_id = fields.Many2one(
        'pharmacy.prescriber',
        string='Prescriber',
        required=True,
        tracking=True,
        index=True
    )
    
    # Prescription Details
    prescription_date = fields.Date(
        string='Prescription Date',
        required=True,
        default=fields.Date.today,
        tracking=True
    )
    prescription_type = fields.Selection([
        ('new', 'New'),
        ('refill', 'Refill'),
        ('transfer', 'Transfer')
    ], string='Type', required=True, default='new', tracking=True)
    
    diagnosis = fields.Char(
        string='Diagnosis',
        tracking=True
    )
    icd_codes = fields.Char(
        string='ICD Codes',
        help='International Classification of Diseases codes'
    )
    refills_allowed = fields.Integer(
        string='Refills Allowed',
        default=0,
        tracking=True
    )
    refills_remaining = fields.Integer(
        string='Refills Remaining',
        default=0,
        tracking=True
    )
    
    # Prescription Items
    prescription_item_ids = fields.One2many(
        'pharmacy.prescription.item',
        'prescription_id',
        string='Prescription Items'
    )
    
    # Status
    status = fields.Selection([
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('partially_filled', 'Partially Filled'),
        ('filled', 'Filled'),
        ('cancelled', 'Cancelled'),
        ('on_hold', 'On Hold'),
    ], string='Status', default='pending', required=True, tracking=True, index=True)
    
    # Verification
    verified_by = fields.Many2one(
        'res.users',
        string='Verified By',
        readonly=True,
        tracking=True
    )
    verification_date = fields.Datetime(
        string='Verification Date',
        readonly=True
    )
    verification_notes = fields.Text(
        string='Verification Notes'
    )
    
    # Attachments
    prescription_image = fields.Binary(
        string='Prescription Image',
        attachment=True
    )
    prescription_image_filename = fields.Char(
        string='Image Filename'
    )
    
    # Warnings and Alerts
    has_controlled_substance = fields.Boolean(
        string='Contains Controlled Substance',
        compute='_compute_has_controlled_substance',
        store=True
    )
    has_allergy_conflict = fields.Boolean(
        string='Allergy Conflict',
        compute='_compute_allergy_conflict',
        store=True
    )
    allergy_warnings = fields.Text(
        string='Allergy Warnings',
        compute='_compute_allergy_conflict',
        store=True
    )
    has_drug_interaction = fields.Boolean(
        string='Drug Interaction Warning',
        compute='_compute_drug_interactions',
        store=True
    )
    interaction_warnings = fields.Text(
        string='Interaction Warnings',
        compute='_compute_drug_interactions',
        store=True
    )
    
    # Related Records
    original_prescription_id = fields.Many2one(
        'pharmacy.prescription',
        string='Original Prescription',
        help='For refills, link to original prescription'
    )
    refill_prescription_ids = fields.One2many(
        'pharmacy.prescription',
        'original_prescription_id',
        string='Refill Prescriptions'
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        readonly=True
    )
    insurance_claim_id = fields.Many2one(
        'pharmacy.insurance.claim',
        string='Insurance Claim',
        readonly=True
    )
    
    # Additional Notes
    pharmacist_notes = fields.Text(
        string='Pharmacist Notes'
    )
    notes = fields.Text(
        string='Notes'
    )
    
    # Computed Fields
    total_amount = fields.Monetary(
        string='Total Amount',
        compute='_compute_total_amount',
        store=True,
        currency_field='currency_id'
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id
    )
    
    _sql_constraints = [
        ('prescription_number_unique', 'UNIQUE(prescription_number)', 
         'Prescription number must be unique!'),
    ]
    
    @api.model
    def create(self, vals):
        if vals.get('prescription_number', _('New')) == _('New'):
            vals['prescription_number'] = self.env['ir.sequence'].next_by_code(
                'pharmacy.prescription') or _('New')
        
        prescription = super(PharmacyPrescription, self).create(vals)
        
        # Update patient tracking
        self.env['pharmacy.patient.tracking'].create({
            'patient_id': prescription.patient_id.id,
            'status': 'prescription_received',
            'timestamp': fields.Datetime.now(),
            'user_id': self.env.user.id,
            'prescription_id': prescription.id,
            'notes': f'Prescription {prescription.prescription_number} received'
        })
        
        # Check if prescriber is active
        if not prescription.prescriber_id.is_active:
            prescription.message_post(
                body=_('Warning: Prescription from inactive prescriber!')
            )
        
        return prescription
    
    @api.depends('prescription_item_ids', 'prescription_item_ids.price_total')
    def _compute_total_amount(self):
        for record in self:
            record.total_amount = sum(record.prescription_item_ids.mapped('price_total'))
    
    @api.depends('prescription_item_ids', 'prescription_item_ids.is_controlled_substance')
    def _compute_has_controlled_substance(self):
        for record in self:
            record.has_controlled_substance = any(
                record.prescription_item_ids.mapped('is_controlled_substance')
            )
    
    @api.depends('patient_id', 'patient_id.allergies', 'prescription_item_ids', 
                 'prescription_item_ids.product_id')
    def _compute_allergy_conflict(self):
        for record in self:
            warnings = []
            if record.patient_id.allergies and record.prescription_item_ids:
                patient_allergies = record.patient_id.allergies.lower()
                for item in record.prescription_item_ids:
                    if item.product_id.name and item.product_id.name.lower() in patient_allergies:
                        warnings.append(
                            f"ALERT: {item.product_id.name} - Patient allergic!"
                        )
            
            record.has_allergy_conflict = bool(warnings)
            record.allergy_warnings = '\n'.join(warnings) if warnings else False
    
    @api.depends('prescription_item_ids', 'prescription_item_ids.product_id')
    def _compute_drug_interactions(self):
        """Basic drug interaction checking - can be enhanced with drug database"""
        for record in self:
            warnings = []
            items = record.prescription_item_ids
            
            # Simple interaction check (should be enhanced with real drug interaction database)
            if len(items) > 1:
                drug_names = [item.product_id.name for item in items if item.product_id]
                # This is a placeholder - real implementation would check drug interaction database
                if len(drug_names) > 1:
                    warnings.append(
                        f"Multiple medications prescribed: {', '.join(drug_names)}. "
                        f"Please verify no drug-drug interactions."
                    )
            
            record.has_drug_interaction = bool(warnings)
            record.interaction_warnings = '\n'.join(warnings) if warnings else False
    
    def action_verify(self):
        """Pharmacist verifies prescription"""
        self.ensure_one()
        
        if self.status != 'pending':
            raise UserError(_('Only pending prescriptions can be verified!'))
        
        # Check for critical warnings
        if self.has_allergy_conflict:
            raise UserError(_(
                'Cannot verify prescription with allergy conflicts!\n\n%s'
            ) % self.allergy_warnings)
        
        # Check stock availability (commented for testing)
        # for item in self.prescription_item_ids:
        #     if item.product_id.qty_available < item.quantity:
        #         raise UserError(_(
        #             'Insufficient stock for %s. Available: %s, Required: %s'
        #         ) % (item.product_id.name, item.product_id.qty_available, item.quantity))
        
        # Verify prescription
        self.write({
            'status': 'verified',
            'verified_by': self.env.user.id,
            'verification_date': fields.Datetime.now()
        })
        
        # Update patient tracking
        self.env['pharmacy.patient.tracking'].create({
            'patient_id': self.patient_id.id,
            'status': 'prescription_verified',
            'timestamp': fields.Datetime.now(),
            'user_id': self.env.user.id,
            'prescription_id': self.id,
            'notes': f'Prescription {self.prescription_number} verified'
        })
        
        # If patient has insurance, verify insurance
        if self.patient_id.insurance_status == 'active':
            self.env['pharmacy.patient.tracking'].create({
                'patient_id': self.patient_id.id,
                'status': 'insurance_verification',
                'timestamp': fields.Datetime.now(),
                'user_id': self.env.user.id,
                'prescription_id': self.id,
                'notes': 'Insurance verification in progress'
            })
            # Auto-create insurance claim
            self._create_insurance_claim()
        
        self.message_post(body=_('Prescription verified by %s') % self.env.user.name)
        
        return True
    
    def action_put_on_hold(self):
        """Put prescription on hold"""
        self.ensure_one()
        self.status = 'on_hold'
        self.message_post(body=_('Prescription put on hold'))
    
    def action_cancel(self):
        """Cancel prescription"""
        self.ensure_one()
        if self.status == 'filled':
            raise UserError(_('Cannot cancel a filled prescription!'))
        self.status = 'cancelled'
        self.message_post(body=_('Prescription cancelled'))
    
    def _create_insurance_claim(self):
        """Create insurance claim for prescription"""
        self.ensure_one()
        if not self.patient_id.insurance_plan_id:
            return
        
        claim = self.env['pharmacy.insurance.claim'].create({
            'patient_id': self.patient_id.id,
            'prescription_id': self.id,
            'insurance_provider_id': self.patient_id.insurance_provider_id.id,
            'insurance_plan_id': self.patient_id.insurance_plan_id.id,
            'prescriber_id': self.prescriber_id.id,
            'claim_date': fields.Date.today(),
            'total_amount': self.total_amount,
        })
        
        self.insurance_claim_id = claim.id
        return claim
    
    def action_create_refill(self):
        """Create a refill prescription"""
        self.ensure_one()
        
        if self.refills_remaining <= 0:
            raise UserError(_('No refills remaining for this prescription!'))
        
        # Create new prescription as refill
        refill_vals = {
            'patient_id': self.patient_id.id,
            'prescriber_id': self.prescriber_id.id,
            'prescription_type': 'refill',
            'original_prescription_id': self.id,
            'prescription_date': fields.Date.today(),
            'diagnosis': self.diagnosis,
            'refills_allowed': 0,  # Refills don't have additional refills
        }
        
        refill = self.create(refill_vals)
        
        # Copy prescription items
        for item in self.prescription_item_ids:
            item.copy({'prescription_id': refill.id})
        
        # Decrease refills remaining
        self.refills_remaining -= 1
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'pharmacy.prescription',
            'res_id': refill.id,
            'view_mode': 'form',
            'target': 'current',
        }
