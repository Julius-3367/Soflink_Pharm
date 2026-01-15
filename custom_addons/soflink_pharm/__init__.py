# -*- coding: utf-8 -*-
from . import models
from . import wizard
from . import controllers

def post_init_hook(env):
    """Post installation hook to set up default data"""
    # Create default pharmacy configuration
    env['pharmacy.config'].create({
        'name': 'Default Pharmacy Configuration',
        'auto_generate_patient_id': True,
        'require_prescription_verification': True,
        'check_drug_interactions': True,
        'enable_insurance': True,
        'enable_mpesa': True,
    })
