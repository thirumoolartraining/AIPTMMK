#!/usr/bin/env python3
"""
Production server runner for Windows
Uses Waitress WSGI server (Windows-compatible alternative to Gunicorn)
"""
import os
from waitress import serve
from app import app

if __name__ == '__main__':
    # Set production environment
    os.environ['FLASK_ENV'] = 'production'
    
    print("=" * 60)
    print("  VOTER ID CARD GENERATOR v4.0 - PRODUCTION MODE")
    print("  Server: http://0.0.0.0:8000/")
    print("  Admin: http://0.0.0.0:8000/admin")
    print("  Database: MySQL | Photos: Cloudinary")
    print("=" * 60)
    
    # Serve with Waitress
    serve(
        app,
        host='0.0.0.0',  # Accept connections from any IP
        port=8000,
        threads=6,
        connection_limit=1000,
        cleanup_interval=30,
        channel_timeout=120
    )