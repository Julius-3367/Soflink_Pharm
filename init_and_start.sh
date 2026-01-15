#!/bin/bash

# Initialize and Start Odoo with Soflink Pharm
cd /home/julius/Soflink_Pharm
source venv/bin/activate

echo "==========================================="
echo "Initializing Odoo Database"
echo "==========================================="

# Initialize database with base module
python odoo/odoo-bin \
    -c odoo.conf \
    -d soflink_pharm \
    -i base \
    --stop-after-init \
    --logfile=logs/init.log

echo "✓ Base modules initialized"
echo ""
echo "==========================================="
echo "Starting Odoo Server"
echo "==========================================="

# Start Odoo server
python odoo/odoo-bin \
    -c odoo.conf \
    --logfile=logs/odoo.log \
    &

sleep 5

if pgrep -f "odoo-bin" > /dev/null; then
    echo "✓ Odoo started successfully on port 8073"
    echo ""
    echo "Access at: http://localhost:8073"
    echo "Database: soflink_pharm"
    echo "Username: admin"
    echo "Password: admin"
    echo ""
    echo "Install 'Soflink Pharm' module from Apps menu"
else
    echo "✗ Failed to start Odoo"
    echo "Check logs/odoo.log for details"
fi
