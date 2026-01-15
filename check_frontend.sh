#!/bin/bash
# Frontend Error Checker for Soflink Pharmacy

echo "======================================================================="
echo "   SOFLINK PHARMACY - FRONTEND ERROR CHECKER"
echo "======================================================================="
echo ""

# Check if Odoo is running
echo "🔍 Checking Odoo Status..."
if curl -s http://localhost:8073 > /dev/null; then
    echo "✅ Odoo is running on http://localhost:8073"
else
    echo "❌ Odoo is not responding!"
    echo "   Try: cd /home/julius/Soflink_Pharm && ./start_odoo.sh"
    exit 1
fi

echo ""
echo "📋 Checking Recent Odoo Logs..."
echo "-----------------------------------------------------------------------"
if [ -f "/home/julius/Soflink_Pharm/logs/odoo.log" ]; then
    echo "Last 20 error lines:"
    grep -i "error\|traceback\|exception\|failed" /home/julius/Soflink_Pharm/logs/odoo.log | tail -20
    if [ $? -ne 0 ]; then
        echo "✅ No recent errors found in logs"
    fi
else
    echo "⚠ Log file not found at /home/julius/Soflink_Pharm/logs/odoo.log"
fi

echo ""
echo "🌐 Testing Frontend Endpoints..."
echo "-----------------------------------------------------------------------"

# Test main login page
if curl -s http://localhost:8073/web/login > /dev/null; then
    echo "✅ Login page accessible"
else
    echo "❌ Login page not accessible"
fi

# Test web client
if curl -s http://localhost:8073/web > /dev/null; then
    echo "✅ Web client accessible"
else
    echo "❌ Web client not accessible"
fi

# Test POS
if curl -s http://localhost:8073/pos/web > /dev/null; then
    echo "✅ POS interface accessible"
else
    echo "⚠ POS interface not accessible"
fi

echo ""
echo "📊 Database Connection Test..."
echo "-----------------------------------------------------------------------"
if psql -U odoo -d soflink_pharm -c "SELECT 1;" > /dev/null 2>&1; then
    echo "✅ Database connection successful"
    
    # Count records
    PATIENTS=$(psql -U odoo -d soflink_pharm -t -c "SELECT count(*) FROM pharmacy_patient;" 2>/dev/null | tr -d ' ')
    PRESCRIPTIONS=$(psql -U odoo -d soflink_pharm -t -c "SELECT count(*) FROM pharmacy_prescription;" 2>/dev/null | tr -d ' ')
    PAYMENTS=$(psql -U odoo -d soflink_pharm -t -c "SELECT count(*) FROM pharmacy_payment;" 2>/dev/null | tr -d ' ')
    
    echo "   📝 Data Summary:"
    echo "      Patients: $PATIENTS"
    echo "      Prescriptions: $PRESCRIPTIONS"
    echo "      Payments: $PAYMENTS"
else
    echo "❌ Database connection failed"
fi

echo ""
echo "🔧 Module Status Check..."
echo "-----------------------------------------------------------------------"

python3 << 'EOF'
import xmlrpc.client

try:
    url = 'http://localhost:8073'
    db = 'soflink_pharm'
    username = 'admin'
    password = 'admin'
    
    common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
    uid = common.authenticate(db, username, password, {})
    models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')
    
    # Check module
    module = models.execute_kw(db, uid, password, 'ir.module.module', 'search_read',
                               [[['name', '=', 'soflink_pharm']]], 
                               {'fields': ['name', 'state', 'latest_version']})
    
    if module:
        print(f"✅ Module: {module[0]['name']}")
        print(f"   State: {module[0]['state']}")
        print(f"   Version: {module[0].get('latest_version', 'N/A')}")
    
    # Check menus
    menus = models.execute_kw(db, uid, password, 'ir.ui.menu', 'search_count',
                             [[['name', '=', 'Soflink Pharm']]])
    print(f"✅ Pharmacy menus: {menus}")
    
    # Check views
    views = models.execute_kw(db, uid, password, 'ir.ui.view', 'search_count',
                             [[['model', 'like', 'pharmacy.%']]])
    print(f"✅ Pharmacy views: {views}")
    
    # Check POS config
    pos = models.execute_kw(db, uid, password, 'pos.config', 'search_read',
                           [[['name', '=', 'Soflink Pharmacy POS']]], 
                           {'fields': ['name', 'id']})
    if pos:
        print(f"✅ POS Config: {pos[0]['name']} (ID: {pos[0]['id']})")
    else:
        print("⚠ POS Config not found")
        
except Exception as e:
    print(f"❌ Error checking module: {str(e)[:100]}")
EOF

echo ""
echo "======================================================================="
echo "   ✅ FRONTEND CHECK COMPLETED"
echo "======================================================================="
echo ""
echo "📍 Access Points:"
echo "   🌐 Main: http://localhost:8073"
echo "   💰 POS: http://localhost:8073/pos/web"
echo "   👤 Login: admin / admin"
echo ""
echo "📚 For detailed testing guide, see:"
echo "   FRONTEND_TESTING_GUIDE.md"
echo ""
echo "🔍 To view live errors:"
echo "   tail -f /home/julius/Soflink_Pharm/logs/odoo.log"
echo ""
echo "======================================================================="
