#!/bin/bash
sudo -i -u frappe bash << 'EOF'
cd frappe-bench
bench --version
# Check installed apps
bench --site all list-apps
sudo nginx -T
bench doctor
