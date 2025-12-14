#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إصلاح مشكلة قاعدة البيانات
"""

import os
import sys
from pathlib import Path
import sqlite3

def fix_database():
    """إصلاح قاعدة البيانات"""
    print("🔧 بدء إصلاح قاعدة البيانات...")
    
    # 1. إنشاء مجلد data إذا لم يكن موجوداً
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    print(f"✅ مجلد data: {data_dir.absolute()}")
    
    # 2. مسار قاعدة البيانات
    db_path = data_dir / 'clinic.db'
    print(f"📁 مسار قاعدة البيانات: {db_path.absolute()}")
    
    # 3. حذف قاعدة البيانات القديمة إذا كانت تالفة
    if db_path.exists():
        try:
            # اختبر إذا كانت قاعدة البيانات صالحة
            conn = sqlite3.connect(str(db_path))
            conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
            conn.close()
            print("ℹ️ قاعدة البيانات موجودة وصالحة")
            return True
        except sqlite3.Error as e:
            print(f"⚠️ قاعدة البيانات تالفة: {e}")
            db_path.unlink()
            print("🗑️ تم حذف قاعدة البيانات التالفة")
    
    # 4. إنشاء قاعدة بيانات جديدة
    print("🛠️ جاري إنشاء قاعدة بيانات جديدة...")
    try:
        conn = sqlite3.connect(str(db_path))
        
        # إنشاء الجداول الأساسية
        conn.execute('''
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                mobile TEXT NOT NULL,
                date_of_birth DATE,
                gender TEXT,
                address TEXT,
                medical_history TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.execute('''
            CREATE TABLE IF NOT EXISTS doctors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                specialty TEXT NOT NULL,
                mobile TEXT,
                email TEXT,
                consultation_fee REAL DEFAULT 0.0,
                is_active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.execute('''
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                doctor_id INTEGER NOT NULL,
                date DATE NOT NULL,
                time TIME NOT NULL,
                status TEXT DEFAULT 'مجدول',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (patient_id) REFERENCES patients (id),
                FOREIGN KEY (doctor_id) REFERENCES doctors (id)
            )
        ''')
        
        conn.commit()
        conn.close()
        
        print("✅ تم إنشاء قاعدة البيانات بنجاح")
        print(f"📊 حجم الملف: {db_path.stat().st_size} bytes")
        
        return True
        
    except Exception as e:
        print(f"❌ فشل إنشاء قاعدة البيانات: {e}")
        return False

def test_database():
    """اختبار قاعدة البيانات"""
    print("\n🔍 اختبار قاعدة البيانات...")
    
    db_path = Path('data/clinic.db')
    
    if not db_path.exists():
        print("❌ قاعدة البيانات غير موجودة")
        return False
    
    try:
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # اختبار الاتصال
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print(f"✅ الاتصال بقاعدة البيانات ناجح")
        print(f"📋 الجداول الموجودة: {[t[0] for t in tables]}")
        
        conn.close()
        return True
        
    except sqlite3.Error as e:
        print(f"❌ فشل اختبار قاعدة البيانات: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("🏥 إصلاح نظام قاعدة البيانات")
    print("=" * 60)
    
    success = fix_database()
    
    if success:
        test_database()
        print("\n🎉 تم إصلاح قاعدة البيانات بنجاح!")
        print("\n🚀 يمكنك الآن تشغيل:")
        print("python run.py")
    else:
        print("\n❌ فشل إصلاح قاعدة البيانات")
        sys.exit(1)
