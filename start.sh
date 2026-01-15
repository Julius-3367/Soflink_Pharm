#!/bin/bash

# Quick Start Script for Soflink Pharm
echo "Starting Soflink Pharm Setup..."

cd /home/julius/Soflink_Pharm

# Clone Odoo 18 if not exists
if [ ! -d "odoo" ]; then
    echo "Cloning Odoo 18..."
    git clone --depth 1 --branch 18.0 https://github.com/odoo/odoo.git odoo
else
    echo "Odoo already cloned"
fi

# Check Python dependencies
echo "Checking Python installation..."
python3 --version

# Install required Python packages (minimal)
echo "Installing minimal Python dependencies..."
pip3 install --user -q psycopg2-binary werkzeug python-dateutil lxml pillow babel passlib psutil reportlab \
    pyserial pyusb qrcode vobject PyPDF2 num2words xlwt xlsxwriter freezegun

# Start Odoo
echo "========================================="
echo "Starting Odoo on port 8073..."
echo "========================================="
echo ""
echo "Access URL: http://localhost:8073"
echo "Database: soflink_pharm"
echo ""
echo "To create database and install module:"
echo "1. Go to http://localhost:8073"
echo "2. Create database 'soflink_pharm'"
echo "3. Install 'Soflink Pharm' module"
echo ""
echo "========================================="

# Activate virtual environment
source venv/bin/activate

# Start Odoo
python odoo/odoo-bin -c odoo.conf --db-filter=^soflink_pharm$ -d soflink_pharm -i soflink_pharm --without-demo=False
