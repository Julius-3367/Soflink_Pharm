# Soflink Pharm - Pharmacy Management System

## Overview
Soflink Pharm is a comprehensive pharmacy point of sale system built on Odoo 18 Community Edition. It provides end-to-end patient tracking, prescription management, insurance processing, and integrated accounting.

## Features

### Patient Management
- Patient registration with comprehensive profiles
- Insurance information tracking
- Allergy and medical history management
- Patient journey tracking from registration to dispensing

### Prescription Management
- Prescription entry and verification
- Drug allergy checking
- Drug interaction warnings
- Refill management
- Controlled substance tracking

### Prescriber Management
- Healthcare provider registration
- License verification
- Prescription history tracking

### Insurance Management
- Insurance provider and plan setup
- Claims processing and tracking
- Coverage verification
- Payment reconciliation

### Point of Sale
- Multi-payment processing (Cash, M-Pesa, Card, Insurance)
- Invoice generation
- Real-time inventory updates

### Reporting
- Daily sales reports
- Prescription reports
- Insurance claims reports
- Payment reports
- Patient journey analytics

## Installation

### Prerequisites
- Ubuntu 20.04+ or similar Linux distribution
- Python 3.8+
- PostgreSQL 12+
- Git

### Quick Installation

1. Clone the repository and run the installation script:
```bash
cd /home/julius/Soflink_Pharm
chmod +x install.sh
./install.sh
```

2. Start Odoo:
```bash
python3 odoo/odoo-bin -c odoo.conf
```

3. Access Odoo at: http://localhost:8073

4. Create a new database named "soflink_pharm"

5. Install the "Soflink Pharm" module

## Configuration

### Initial Setup
1. Go to Soflink Pharm > Configuration > Settings
2. Configure insurance processing options
3. Set up M-Pesa payment gateway (if needed)
4. Configure automatic patient ID generation

### User Roles
- **Pharmacy User**: Basic access
- **Pharmacy Technician**: Patient registration, inventory
- **Pharmacist**: Prescription verification, dispensing
- **Pharmacy Cashier**: POS operations, payments
- **Pharmacy Manager**: Reports, approvals, oversight
- **Pharmacy Administrator**: Full system configuration

## Workflow

### Patient Registration → Dispensing Workflow
1. Patient arrives and is registered
2. Prescription is submitted and entered
3. Insurance verification (if applicable)
4. Pharmacist verifies prescription
5. Drugs are prepared
6. Payment is processed at POS
7. Drugs are dispensed
8. Patient journey completed

## Support
For support, please contact Soflink Solutions.

## License
LGPL-3

## Version
1.0.0 - Odoo 18 Community Edition
