#!/usr/bin/env python3
"""
Local development server startup script
Runs Flask app on port 5000 with external access
"""
import os
from app import app

if __name__ == '__main__':
    print("=" * 60)
    print("  VOTER ID CARD GENERATOR v4.0")
    print("  User  : http://0.0.0.0:5000/")
    print("  Admin : http://0.0.0.0:5000/admin")
    print("  WhatsApp Webhook : http://0.0.0.0:5000/whatsapp/webhook")
    print("  Database: MySQL | Photos: Cloudinary")
    print("=" * 60)
    print("  WARNING: This is a development server. Do not use it in a production deployment.")
    print("  Use a production WSGI server instead.")
    print("=" * 60)

    app.run(host='0.0.0.0', port=5000, debug=False)