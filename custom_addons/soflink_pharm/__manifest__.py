# -*- coding: utf-8 -*-
{
    'name': 'Soflink Pharm - Pharmacy Management System',
    'version': '18.0.1.0.0',
    'category': 'Healthcare/Pharmacy',
    'summary': 'Comprehensive Pharmacy Point of Sale with Patient Tracking, Prescription Management, and Insurance Processing',
    'description': """
        Soflink Pharm - Complete Pharmacy Management System
        ====================================================
        
        Features:
        ---------
        * Patient Registration and Management
        * Prescription Management with Verification
        * Prescriber Tracking
        * Insurance Claims Processing
        * Multi-Channel Payment Processing (Cash, M-Pesa, Card, Insurance)
        * Pharmacy-Specific Reporting
        * Integrated Accounting
        * End-to-End Patient Journey Tracking
        * Point of Sale Integration
        
        This module integrates with Odoo's standard modules:
        - Inventory Management
        - Invoicing
        - Accounting
        - Contacts
        - Point of Sale
        - Purchase
    """,
    'author': 'Soflink Solutions',
    'website': 'https://www.soflink.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'mail',
        'product',
        'stock',
        'account',
    ],
    'data': [
        # Security
        'security/pharmacy_security.xml',
        'security/ir.model.access.csv',
        
        # Data
        'data/sequence_data.xml',
        'data/patient_status_data.xml',
        'data/pharmacy_account_data.xml',
        
        # Views - Patient Management
        'views/patient_views.xml',
        'views/patient_tracking_views.xml',
        
        # Views - Prescription Management
        'views/prescription_views.xml',
        'views/prescription_item_views.xml',
        
        # Views - Prescriber Management
        'views/prescriber_views.xml',
        
        # Views - Insurance Management
        'views/insurance_provider_views.xml',
        'views/insurance_plan_views.xml',
        'views/insurance_claim_views.xml',
        
        # Views - POS
        'views/pharmacy_pos_views.xml',
        'views/payment_views.xml',
        
        # Views - Reporting
        'views/report_views.xml',
        
        # Views - Configuration
        'views/pharmacy_config_views.xml',
        
        # Menus
        'views/menu_views.xml',
        
        # Reports
        'reports/prescription_report.xml',
        'reports/invoice_report.xml',
        'reports/daily_sales_report.xml',
        'reports/insurance_report.xml',
        
        # Wizards
        'wizard/insurance_verification_wizard.xml',
        'wizard/payment_wizard.xml',
        'wizard/report_wizard.xml',
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'soflink_pharm/static/src/js/**/*',
            'soflink_pharm/static/src/css/**/*',
        ],
        'point_of_sale._assets_pos': [
            'soflink_pharm/static/src/pos/**/*',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'post_init_hook': 'post_init_hook',
}
