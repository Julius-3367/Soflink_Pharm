# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class PharmacyPrescriptionItem(models.Model):
    _name = 'pharmacy.prescription.item'
    _description = 'Prescription Line Item'
    _rec_name = 'product_id'
    
    prescription_id = fields.Many2one(
        'pharmacy.prescription',
        string='Prescription',
        required=True,
        ondelete='cascade',
        index=True
    )
    
    # Drug Information
    product_id = fields.Many2one(
        'product.product',
        string='Drug',
        required=True
    )
    drug_code = fields.Char(
        string='Drug Code/NDC',
        help='National Drug Code or local drug code'
    )
    strength = fields.Char(
        string='Strength',
        help='e.g., 500mg, 10ml'
    )
    dosage_form = fields.Selection([
        ('tablet', 'Tablet'),
        ('capsule', 'Capsule'),
        ('syrup', 'Syrup'),
        ('injection', 'Injection'),
        ('cream', 'Cream'),
        ('ointment', 'Ointment'),
        ('drops', 'Drops'),
        ('inhaler', 'Inhaler'),
        ('patch', 'Patch'),
        ('other', 'Other'),
    ], string='Dosage Form')
    
    # Prescription Details
    quantity = fields.Float(
        string='Quantity Prescribed',
        required=True,
        default=1.0
    )
    quantity_dispensed = fields.Float(
        string='Quantity Dispensed',
        default=0.0
    )
    quantity_remaining = fields.Float(
        string='Quantity Remaining',
        compute='_compute_quantity_remaining',
        store=True
    )
    
    directions = fields.Text(
        string='Directions for Use (SIG)',
        required=True,
        help='e.g., Take 1 tablet twice daily after meals'
    )
    duration_days = fields.Integer(
        string='Duration (Days)',
        help='Treatment duration in days'
    )
    
    # Pricing
    price_unit = fields.Monetary(
        string='Unit Price',
        currency_field='currency_id',
        compute='_compute_price_unit',
        store=True,
        readonly=False
    )
    price_total = fields.Monetary(
        string='Total Price',
        currency_field='currency_id',
        compute='_compute_price_total',
        store=True
    )
    currency_id = fields.Many2one(
        'res.currency',
        related='prescription_id.currency_id',
        store=True
    )
    
    # Refill and Substitution
    refill_number = fields.Integer(
        string='Refill Number',
        default=0
    )
    substitution_allowed = fields.Boolean(
        string='Substitution Allowed',
        default=True
    )
    
    # Drug Classification
    is_controlled_substance = fields.Boolean(
        string='Controlled Substance',
        help='Mark if drug is a controlled substance requiring special handling'
    )
    
    # Stock Information
    stock_available = fields.Float(
        string='Stock Available',
        related='product_id.qty_available',
        readonly=True
    )
    
    # Notes
    notes = fields.Text(
        string='Notes'
    )
    
    @api.depends('quantity', 'quantity_dispensed')
    def _compute_quantity_remaining(self):
        for record in self:
            record.quantity_remaining = record.quantity - record.quantity_dispensed
    
    @api.depends('product_id')
    def _compute_price_unit(self):
        for record in self:
            if record.product_id:
                record.price_unit = record.product_id.list_price
            else:
                record.price_unit = 0.0
    
    @api.depends('quantity', 'price_unit')
    def _compute_price_total(self):
        for record in self:
            record.price_total = record.quantity * record.price_unit
    
    @api.constrains('quantity', 'quantity_dispensed')
    def _check_quantities(self):
        for record in self:
            if record.quantity <= 0:
                raise ValidationError(_('Quantity must be greater than zero!'))
            if record.quantity_dispensed > record.quantity:
                raise ValidationError(_('Dispensed quantity cannot exceed prescribed quantity!'))
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Auto-fill drug code and check stock"""
        if self.product_id:
            self.drug_code = self.product_id.default_code or ''
            if self.product_id.qty_available <= 0:
                return {
                    'warning': {
                        'title': _('Stock Warning'),
                        'message': _('This drug is out of stock!')
                    }
                }
