#!/bin/bash

# Start Odoo Server for Soflink Pharm
echo "==========================================="
echo "Starting Odoo 18 with Soflink Pharm"
echo "==========================================="

cd /home/julius/Soflink_Pharm

# Activate virtual environment
source venv/bin/activate

# Kill any existing Odoo process
pkill -f "odoo-bin" 2>/dev/null

# Create logs directory
mkdir -p logs

echo "Starting Odoo server on port 8073..."
echo "Log file: logs/odoo.log"
echo ""
echo "Access URL: http://localhost:8073"
echo ""
echo "Initial setup:"
echo "  1. Create database: soflink_pharm"
echo "  2. Email: admin@soflink.com"
echo "  3. Password: admin"
echo "  4. Install 'Soflink Pharm - Pharmacy Management System' module"
echo ""
echo "==========================================="

# Start Odoo
python odoo/odoo-bin \
    -c odoo.conf \
    --logfile=logs/odoo.log \
    --log-level=info \
    & 

# Wait a bit and check if it started
sleep 3
if pgrep -f "odoo-bin" > /dev/null; then
    echo "✓ Odoo started successfully!"
    echo "✓ PID: $(pgrep -f 'odoo-bin')"
else
    echo "✗ Failed to start Odoo. Check logs/odoo.log"
fi

echo ""
echo "To stop Odoo: pkill -f odoo-bin"
echo "To view logs: tail -f logs/odoo.log"
echo "==========================================="
