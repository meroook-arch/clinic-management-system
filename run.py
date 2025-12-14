#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تشغيل نظام إدارة العيادة
"""

import os
import sys
from pathlib import Path

# إضافة مجلد src إلى المسار
current_dir = Path(__file__).parent
src_dir = current_dir / 'src'
sys.path.insert(0, str(src_dir))

def check_dependencies():
    """التحقق من المكتبات المطلوبة"""
    try:
        import flask
        print("✅ Flask مثبت")
        return True
    except ImportError:
        print("❌ Flask غير مثبت")
        print("📦 جاري تثبيت المكتبات...")
        try:
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            return True
        except:
            print("⚠️ يمكنك تثبيت المكتبات يدوياً:")
            print("pip install Flask Flask-SQLAlchemy pandas python-dotenv")
            return False

def main():
    print("=" * 60)
    print("🏥 نظام إدارة العيادة الطبية - النسخة 1.0")
    print("=" * 60)
    
    if not check_dependencies():
        return
    
    # استيراد التطبيق
    try:
        from app import app
    except ImportError as e:
        print(f"❌ خطأ في استيراد التطبيق: {e}")
        return
    
    print(f"\n✅ النظام يعمل على: http://localhost:5000")
    print("📌 اضغط Ctrl+C لإيقاف التشغيل")
    print("=" * 60)
    
    # إنشاء المجلدات المطلوبة
    for folder in ['static/uploads', 'static/exports', 'data', 'reports']:
        os.makedirs(folder, exist_ok=True)
    
    # تشغيل التطبيق
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )

if __name__ == '__main__':
    main()
