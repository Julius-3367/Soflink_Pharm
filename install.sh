#!/bin/bash

# Soflink Pharm Installation Script
# This script sets up Odoo 18 with the Soflink Pharm module

echo "======================================"
echo "Soflink Pharm Installation Script"
echo "======================================"

# Set working directory
cd /home/julius/Soflink_Pharm

# Check if Python and pip are installed
if ! command -v python3 &> /dev/null; then
    echo "Python3 is not installed. Installing..."
    sudo apt-get update
    sudo apt-get install -y python3 python3-pip python3-dev
fi

# Check if PostgreSQL is installed
if ! command -v psql &> /dev/null; then
    echo "PostgreSQL is not installed. Installing..."
    sudo apt-get install -y postgresql postgresql-client
fi

# Install system dependencies for Odoo
echo "Installing system dependencies..."
sudo apt-get install -y \
    git \
    build-essential \
    wget \
    python3-pil \
    python3-lxml \
    python3-ldap \
    python3-dev \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libtiff5-dev \
    libjpeg8-dev \
    libopenjp2-7-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libxcb1-dev \
    libpq-dev \
    node-less \
    npm

# Clone Odoo 18 if not exists
if [ ! -d "odoo" ]; then
    echo "Cloning Odoo 18..."
    git clone --depth 1 --branch 18.0 https://github.com/odoo/odoo.git
else
    echo "Odoo directory already exists"
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip3 install -r odoo/requirements.txt

# Set up PostgreSQL user and database
echo "Setting up PostgreSQL..."
sudo -u postgres psql -c "CREATE USER odoo WITH CREATEDB PASSWORD 'odoo';" 2>/dev/null || echo "User already exists"
sudo -u postgres psql -c "CREATE DATABASE soflink_pharm OWNER odoo;" 2>/dev/null || echo "Database already exists"

# Create necessary directories
mkdir -p data
mkdir -p logs

echo "======================================"
echo "Installation Complete!"
echo "======================================"
echo ""
echo "To start Odoo, run:"
echo "  python3 odoo/odoo-bin -c odoo.conf"
echo ""
echo "Access Odoo at: http://localhost:8073"
echo "Database: soflink_pharm"
echo "======================================"
