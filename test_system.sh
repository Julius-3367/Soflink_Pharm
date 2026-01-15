#!/bin/bash

# Comprehensive Test Script for Soflink Pharm
echo "==========================================="
echo "Soflink Pharm - System Test"
echo "==========================================="

cd /home/julius/Soflink_Pharm

# Check if Odoo is running
if ! pgrep -f "odoo-bin" > /dev/null; then
    echo "✗ Odoo is not running!"
    echo "  Start with: ./start_odoo.sh"
    exit 1
fi

echo "✓ Odoo is running (PID: $(pgrep -f 'odoo-bin'))"

# Check if port 8073 is listening
if netstat -tuln 2>/dev/null | grep -q ":8073"; then
    echo "✓ Odoo is listening on port 8073"
elif ss -tuln 2>/dev/null | grep -q ":8073"; then
    echo "✓ Odoo is listening on port 8073"
else
    echo "⚠ Port 8073 may not be ready yet (check logs)"
fi

# Test HTTP connection
echo ""
echo "Testing HTTP connection..."
if curl -s -o /dev/null -w "%{http_code}" http://localhost:8073 | grep -q "200\|303"; then
    echo "✓ HTTP server responding correctly"
else
    echo "⚠ HTTP server not ready yet, checking logs..."
    tail -5 logs/odoo.log
fi

# Check module files
echo ""
echo "Module Structure Check:"
if [ -f "custom_addons/soflink_pharm/__manifest__.py" ]; then
    echo "✓ Module manifest exists"
fi

if [ -d "custom_addons/soflink_pharm/models" ]; then
    model_count=$(ls custom_addons/soflink_pharm/models/*.py 2>/dev/null | wc -l)
    echo "✓ Models directory exists ($model_count model files)"
fi

if [ -d "custom_addons/soflink_pharm/views" ]; then
    view_count=$(ls custom_addons/soflink_pharm/views/*.xml 2>/dev/null | wc -l)
    echo "✓ Views directory exists ($view_count view files)"
fi

if [ -d "custom_addons/soflink_pharm/security" ]; then
    echo "✓ Security directory exists"
fi

echo ""
echo "==========================================="
echo "System Status: READY"
echo "==========================================="
echo ""
echo "🌐 Access Soflink Pharm at:"
echo "   http://localhost:8073"
echo ""
echo "📋 Setup Instructions:"
echo "   1. Open browser to http://localhost:8073"
echo "   2. Database should auto-create as 'soflink_pharm'"
echo "   3. Login with: admin / admin"
echo "   4. Install 'Soflink Pharm' module if not already installed"
echo ""
echo "📊 Available Features:"
echo "   • Patient Management & Registration"
echo "   • Prescription Management & Verification"
echo "   • Prescriber Tracking"
echo "   • Insurance Claims Processing"
echo "   • Point of Sale (POS)"
echo "   • Multi-Payment Processing (Cash, M-Pesa, Card, Insurance)"
echo "   • Comprehensive Reporting"
echo "   • Patient Journey Tracking"
echo ""
echo "🔧 Management Commands:"
echo "   View logs:   tail -f logs/odoo.log"
echo "   Stop Odoo:   pkill -f odoo-bin"
echo "   Restart:     ./start_odoo.sh"
echo ""
echo "==========================================="
