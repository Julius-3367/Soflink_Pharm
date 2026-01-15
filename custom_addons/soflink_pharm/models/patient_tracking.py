# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class PharmacyPatientTracking(models.Model):
    _name = 'pharmacy.patient.tracking'
    _description = 'Patient Journey Tracking'
    _order = 'timestamp desc'
    _rec_name = 'patient_id'
    
    patient_id = fields.Many2one(
        'pharmacy.patient',
        string='Patient',
        required=True,
        ondelete='cascade',
        index=True
    )
    status = fields.Selection([
        ('registered', 'Registered'),
        ('prescription_received', 'Prescription Received'),
        ('insurance_verification', 'Insurance Verification'),
        ('prescription_verified', 'Prescription Verified'),
        ('drugs_prepared', 'Drugs Prepared'),
        ('payment_processed', 'Payment Processed'),
        ('dispensed', 'Dispensed'),
        ('completed', 'Completed'),
    ], string='Status', required=True, default='registered', index=True)
    
    timestamp = fields.Datetime(
        string='Timestamp',
        required=True,
        default=fields.Datetime.now,
        index=True
    )
    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        default=lambda self: self.env.user
    )
    notes = fields.Text(
        string='Notes'
    )
    
    # Related prescription
    prescription_id = fields.Many2one(
        'pharmacy.prescription',
        string='Related Prescription',
        ondelete='cascade'
    )
    
    # Related payment/invoice
    payment_id = fields.Many2one(
        'pharmacy.payment',
        string='Related Payment',
        ondelete='set null'
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Related Invoice',
        ondelete='set null'
    )
    
    # Time tracking
    time_in_status = fields.Float(
        string='Time in Status (minutes)',
        compute='_compute_time_in_status',
        store=True
    )
    
    @api.depends('timestamp', 'patient_id.tracking_ids')
    def _compute_time_in_status(self):
        for record in self:
            # Find next status change
            next_tracking = self.search([
                ('patient_id', '=', record.patient_id.id),
                ('timestamp', '>', record.timestamp)
            ], order='timestamp asc', limit=1)
            
            if next_tracking:
                time_diff = next_tracking.timestamp - record.timestamp
                record.time_in_status = time_diff.total_seconds() / 60
            else:
                # If no next status, calculate from current time
                time_diff = fields.Datetime.now() - record.timestamp
                record.time_in_status = time_diff.total_seconds() / 60
    
    @api.model
    def create(self, vals):
        """Create tracking record and send notifications if needed"""
        tracking = super(PharmacyPatientTracking, self).create(vals)
        
        # Check for alerts (patient stuck > 30 minutes)
        if tracking.time_in_status > 30:
            tracking._send_alert()
        
        return tracking
    
    def _send_alert(self):
        """Send alert for patients stuck in status"""
        self.ensure_one()
        # Create activity for pharmacy manager
        self.env['mail.activity'].create({
            'res_id': self.patient_id.id,
            'res_model_id': self.env['ir.model']._get('pharmacy.patient').id,
            'user_id': self.env.ref('soflink_pharm.group_pharmacy_manager').users[0].id if self.env.ref('soflink_pharm.group_pharmacy_manager').users else self.env.user.id,
            'summary': f'Patient {self.patient_id.patient_id} stuck in {self.status}',
            'note': f'Patient has been in {self.status} status for {self.time_in_status:.0f} minutes',
        })
    
    @api.model
    def get_patients_by_status(self, status=None):
        """Get patients grouped by current status"""
        domain = []
        if status:
            domain = [('status', '=', status)]
        
        # Get latest tracking record for each patient
        patients = {}
        for tracking in self.search(domain, order='timestamp desc'):
            if tracking.patient_id.id not in patients:
                patients[tracking.patient_id.id] = tracking
        
        return list(patients.values())
