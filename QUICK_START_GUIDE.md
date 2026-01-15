# Soflink Pharm - Quick Start Guide

## 🚀 Accessing the System

**URL:** http://localhost:8073  
**Username:** admin  
**Password:** admin  
**Database:** soflink_pharm

---

## 📋 Main Menus

### 1. Patients
- View all registered patients
- Register new patients  
- Manage patient information
- View patient history and prescriptions

### 2. Prescriptions
- Create new prescriptions
- Verify prescriptions
- Track prescription status
- View prescription history

### 3. Payments
- Record cash payments
- Process M-Pesa payments
- Process card payments
- View payment history

### 4. Insurance
- Manage insurance providers (NHIF, AAR, Jubilee)
- Configure insurance plans
- Process insurance claims
- Track claim status

### 5. Products (Medicines)
- View medicine catalog
- Add new medicines
- Update prices
- Manage stock levels

### 6. Prescribers (Doctors)
- Register doctors/prescribers
- Manage prescriber information
- Track prescriptions by prescriber

---

## 💡 Common Workflows

### Creating a Cash Sale

1. **Create Prescription:**
   - Go to Prescriptions → Create
   - Select Patient
   - Select Prescriber
   - Add Prescription Items (medicines)
   - Save

2. **Verify Prescription:**
   - Open the prescription
   - Click "Verify" button
   - System checks for drug interactions and allergies

3. **Record Payment:**
   - Go to Payments → Create
   - Select the prescription
   - Payment Method: Cash
   - Enter amount
   - Click "Confirm Payment"

### Processing M-Pesa Payment

1. Create and verify prescription (steps above)
2. Go to Payments → Create
3. Select Payment Method: M-Pesa
4. Enter:
   - M-Pesa Transaction Code
   - Phone Number
   - Amount
5. Click "Confirm Payment"

### Processing Card Payment

1. Create and verify prescription
2. Go to Payments → Create
3. Select Payment Method: Card
4. Enter:
   - Card Type (Visa/Mastercard)
   - Last 4 digits
   - Authorization Code
   - Amount
5. Click "Confirm Payment"

### Insurance Claim

1. Register patient with insurance plan
2. Create prescription for patient
3. Verify prescription
4. System automatically creates insurance claim
5. View claim in Insurance → Claims
6. Process patient copay amount

---

## 🏥 Sample Data Available

### Patients
- Wanjiru Kimani (PAT-000001)
- Kipchoge Rotich (PAT-000002) 
- Amina Hassan (PAT-000003) - has Jubilee Insurance
- John Ochieng (PAT-000004) - has NHIF Insurance

### Doctors
- Dr. Wanjiku Kamau (KMC-2024-001)
- Dr. Omondi Otieno (KMC-2024-002)
- Dr. Aisha Mohamed (KMC-2024-003)

### Medicines
- Paracetamol 500mg - KES 100
- Amoxicillin 250mg - KES 250
- Ibuprofen 400mg - KES 150
- Ciprofloxacin 500mg - KES 300
- Metformin 850mg - KES 120
- Amlodipine 5mg - KES 100
- Omeprazole 20mg - KES 180

### Insurance Providers
- NHIF (80% coverage, 20% copay)
- AAR Healthcare (85% coverage, 15% copay)
- Jubilee Insurance (90% coverage, 10% copay)

---

## 🔧 Administration

### User Roles
- **Pharmacy Admin:** Full system access
- **Pharmacy Manager:** Manage operations
- **Pharmacist:** Verify prescriptions, dispense medicines
- **Cashier:** Process payments
- **Pharmacy Technician:** Assist with inventory

### Adding New Medicine

1. Go to Products → Create
2. Enter:
   - Product Name (e.g., "Aspirin 100mg Tablets")
   - Product Code (e.g., "ASP100")
   - Sales Price
   - Category: Medicines
3. Save

### Adding New Patient

1. Go to Patients → Create
2. Enter:
   - Full Name
   - Patient Number (auto-generated)
   - Date of Birth
   - Phone Number
   - Email (optional)
   - Address
   - Insurance Plan (if applicable)
3. Save

### Creating Insurance Claim

Insurance claims are **automatically created** when you verify a prescription for a patient who has an active insurance plan.

To manually create:
1. Go to Insurance → Claims → Create
2. Select Patient (must have insurance)
3. Select Prescription
4. System auto-fills insurance details
5. Submit claim

---

## 📊 Reports & Analytics

### Available Reports
- Daily Sales Report
- Payment Summary by Method
- Insurance Claims Report
- Prescription History
- Low Stock Alert
- Patient Visit History

### Accessing Reports
1. Go to Reporting menu
2. Select desired report type
3. Set date range
4. Generate report

---

## 🔐 Security Best Practices

1. **Change default password** immediately
2. Assign users to appropriate security groups
3. Regularly backup the database
4. Keep Odoo updated
5. Use HTTPS in production

---

## 🆘 Troubleshooting

### Cannot login?
- Check username: admin
- Check password: admin
- Ensure Odoo is running: http://localhost:8073

### Odoo not starting?
```bash
cd /home/julius/Soflink_Pharm
./start_odoo.sh
```

### Need to restart Odoo?
```bash
pkill -f "python.*odoo-bin"
cd /home/julius/Soflink_Pharm
./odoo/odoo-bin -c odoo.conf
```

### Database issues?
- Check PostgreSQL is running
- Database name: soflink_pharm
- Default port: 5432

---

## 📞 Support

For technical support or questions about the Soflink Pharm system, refer to:
- TEST_RESULTS.md - Complete test documentation
- README.md - System overview
- Odoo Documentation: https://www.odoo.com/documentation/18.0/

---

**System Version:** 18.0.1.0.0  
**Last Updated:** January 15, 2026  
**Status:** ✅ Fully Operational
