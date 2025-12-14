#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إضافة بيانات تجريبية لنظام العيادة
"""

import sys
from pathlib import Path

# إضافة مجلد src إلى المسار
sys.path.insert(0, str(Path(__file__).parent))

from src.app import app
from src.database import db
from src.models import Patient, Doctor, Appointment
from datetime import datetime, date, time

def add_sample_data():
    """إضافة بيانات تجريبية"""
    with app.app_context():
        print("🔍 جاري إضافة بيانات تجريبية...")
        
        # التحقق إذا كانت البيانات موجودة مسبقاً
        if Patient.query.count() > 0:
            print("⚠️ قاعدة البيانات تحتوي على بيانات بالفعل")
            return
        
        # 1. إضافة مرضى
        patients = [
            Patient(
                full_name="أحمد محمد",
                mobile="0551234567",
                gender="ذكر",
                date_of_birth=date(1990, 5, 15),
                address="الرياض - حي العليا"
            ),
            Patient(
                full_name="فاطمة علي",
                mobile="0557654321", 
                gender="أنثى",
                date_of_birth=date(1985, 8, 22),
                address="جدة - حي الصفا"
            ),
            Patient(
                full_name="خالد حسن",
                mobile="0509876543",
                gender="ذكر",
                date_of_birth=date(1995, 3, 10),
                address="الدمام - حي الراكة"
            ),
            Patient(
                full_name="نورة عبدالله",
                mobile="0541122334",
                gender="أنثى", 
                date_of_birth=date(2000, 11, 5),
                address="الرياض - حي النخيل"
            )
        ]
        
        # 2. إضافة أطباء
        doctors = [
            Doctor(
                full_name="د. سامي حسين",
                specialty="طب عام",
                mobile="0501112233",
                email="dr.sami@clinic.com",
                consultation_fee=150.0
            ),
            Doctor(
                full_name="د. لينا أحمد",
                specialty="أطفال",
                mobile="0504445566",
                email="dr.lina@clinic.com",
                consultation_fee=200.0
            ),
            Doctor(
                full_name="د. محمد الخالد",
                specialty="جراحة عظام",
                mobile="0507778899",
                email="dr.mohammed@clinic.com",
                consultation_fee=300.0
            )
        ]
        
        # حفظ المرضى والأطباء
        db.session.add_all(patients + doctors)
        db.session.commit()
        
        print(f"✅ تم إضافة {len(patients)} مريض")
        print(f"✅ تم إضافة {len(doctors)} طبيب")
        
        # 3. إضافة مواعيد
        appointments = [
            Appointment(
                patient_id=patients[0].id,
                doctor_id=doctors[0].id,
                date=date.today(),
                time=time(9, 0),
                status="مؤكد",
                notes="فحص دوري"
            ),
            Appointment(
                patient_id=patients[1].id,
                doctor_id=doctors[1].id, 
                date=date.today(),
                time=time(10, 30),
                status="مجدول",
                notes="متابعة حالة"
            ),
            Appointment(
                patient_id=patients[2].id,
                doctor_id=doctors[0].id,
                date=date(2025, 12, 15),
                time=time(11, 15),
                status="مؤكد",
                notes="شكوى من ألم في الظهر"
            ),
            Appointment(
                patient_id=patients[3].id,
                doctor_id=doctors[2].id,
                date=date(2025, 12, 16),
                time=time(14, 0),
                status="مجدول",
                notes="مراجعة ما بعد العملية"
            )
        ]
        
        db.session.add_all(appointments)
        db.session.commit()
        
        print(f"✅ تم إضافة {len(appointments)} موعد")
        print("🎉 تمت إضافة البيانات التجريبية بنجاح!")
        
        # عرض ملخص
        print("\n📊 ملخص قاعدة البيانات:")
        print(f"   👥 المرضى: {Patient.query.count()}")
        print(f"   👨‍⚕️ الأطباء: {Doctor.query.count()}")
        print(f"   📅 المواعيد: {Appointment.query.count()}")

if __name__ == '__main__':
    add_sample_data()
