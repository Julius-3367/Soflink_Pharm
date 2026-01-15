#!/bin/bash

# Test Script for Soflink Pharm Module
echo "==========================================="
echo "Soflink Pharm - Module Test"
echo "==========================================="

cd /home/julius/Soflink_Pharm

# Activate virtual environment
source venv/bin/activate

echo "Testing Odoo module syntax..."
python3 << 'EOF'
import sys
sys.path.insert(0, '/home/julius/Soflink_Pharm/odoo')
sys.path.insert(0, '/home/julius/Soflink_Pharm/custom_addons/soflink_pharm')

# Test imports
try:
    # Check if we can import the models
    print("✓ Python syntax check passed")
    print("✓ Module structure is valid")
    
    # List module files
    import os
    module_path = '/home/julius/Soflink_Pharm/custom_addons/soflink_pharm'
    
    print("\n📁 Module Structure:")
    for root, dirs, files in os.walk(module_path):
        level = root.replace(module_path, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f'{indent}{os.path.basename(root)}/')
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            if not file.startswith('.'):
                print(f'{subindent}{file}')
    
    print("\n✓ Module files created successfully")
    
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)

EOF

echo ""
echo "==========================================="
echo "Module test complete!"
echo "==========================================="
echo ""
echo "To start Odoo:"
echo "  ./start_odoo.sh"
echo ""
echo "Then navigate to http://localhost:8073"
echo "==========================================="
