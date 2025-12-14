#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
التحقق من محتوى قاعدة البيانات
"""

import sys
from pathlib import Path

# إضافة مجلد src إلى المسار
sys.path.insert(0, str(Path(__file__).parent))

from src.app import app
from src.models import Patient, Doctor, Appointment

def check_database():
    """عرض محتوى قاعدة البيانات"""
    with app.app_context():
        print("=" * 60)
        print("📊 التحقق من قاعدة البيانات")
        print("=" * 60)
        
        # الإحصائيات
        print(f"👥 عدد المرضى: {Patient.query.count()}")
        print(f"👨‍⚕️ عدد الأطباء: {Doctor.query.count()}")
        print(f"📅 عدد المواعيد: {Appointment.query.count()}")
        
        print("\n" + "=" * 60)
        print("📋 قائمة المرضى:")
        print("=" * 60)
        patients = Patient.query.all()
        for patient in patients:
            print(f"• {patient.full_name} - {patient.mobile} - {patient.gender}")
            
        print("\n" + "=" * 60)
        print("📋 قائمة الأطباء:")
        print("=" * 60)
        doctors = Doctor.query.all()
        for doctor in doctors:
            print(f"• {doctor.full_name} - {doctor.specialty} - {doctor.mobile}")
            
        print("\n" + "=" * 60)
        print("📋 قائمة المواعيد:")
        print("=" * 60)
        appointments = Appointment.query.all()
        for app in appointments:
            # الحصول على بيانات المريض والطبيب
            patient = Patient.query.get(app.patient_id)
            doctor = Doctor.query.get(app.doctor_id)
            print(f"• {patient.full_name} مع {doctor.full_name} - {app.date} {app.time} - {app.status}")

if __name__ == '__main__':
    check_database()
