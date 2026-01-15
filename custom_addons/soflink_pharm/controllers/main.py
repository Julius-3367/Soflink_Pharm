# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class PharmacyController(http.Controller):
    
    @http.route('/pharmacy/patient/<int:patient_id>', type='http', auth='user')
    def patient_detail(self, patient_id, **kwargs):
        patient = request.env['pharmacy.patient'].browse(patient_id)
        return request.render('soflink_pharm.patient_detail_template', {
            'patient': patient
        })
    
    @http.route('/pharmacy/pos/queue', type='json', auth='user')
    def pos_queue(self, **kwargs):
        # Get verified prescriptions ready for POS
        prescriptions = request.env['pharmacy.prescription'].search([
            ('status', '=', 'verified')
        ])
        return prescriptions.read(['id', 'patient_id', 'prescription_number'])
