#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
التطبيق الرئيسي لنظام إدارة العيادة الطبية
"""

import os
from datetime import datetime, date, time
from flask import Flask, render_template, jsonify, request
from src.database import db, init_db
from src.models import Patient, Doctor, Appointment

# إنشاء تطبيق Flask
app = Flask(__name__,
            template_folder='../templates',
            static_folder='../static')

# إعدادات التطبيق
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-change-in-production')

# تهيئة قاعدة البيانات
init_db(app)

# ==================== Routes ====================

@app.route('/')
def index():
    """الصفحة الرئيسية"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """لوحة التحكم"""
    return render_template('dashboard.html')

@app.route('/patients')
def patients_page():
    """صفحة المرضى"""
    return "<h1>صفحة المرضى - تحت التطوير</h1>"

@app.route('/doctors')
def doctors_page():
    """صفحة الأطباء"""
    return "<h1>صفحة الأطباء - تحت التطوير</h1>"

# ==================== API Routes ====================

@app.route('/api/health')
def health_check():
    """فحص صحة النظام"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0',
        'message': 'نظام إدارة العيادة يعمل بشكل طبيعي',
        'database': 'SQLite - جاهز'
    })

@app.route('/api/stats')
def get_stats():
    """إحصائيات النظام"""
    with app.app_context():
        total_patients = Patient.query.count()
        total_doctors = Doctor.query.count()
        total_appointments = Appointment.query.count()
        
        # مواعيد اليوم
        today = date.today()
        today_appointments = Appointment.query.filter_by(date=today).count()
    
    return jsonify({
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'today_appointments': today_appointments,
        'revenue': total_appointments * 100,  # مثال: 100 لكل موعد
        'system_status': 'مستقر وجاهز للعمل'
    })

@app.route('/api/appointments', methods=['GET', 'POST'])
def appointments_api():
    """API للمواعيد"""
    if request.method == 'GET':
        # جلب جميع المواعيد
        with app.app_context():
            appointments = Appointment.query.all()
            result = [app.to_dict() for app in appointments]
        
        return jsonify(result)
    
    elif request.method == 'POST':
        # إضافة موعد جديد
        try:
            data = request.json
            
            # التحقق من البيانات المطلوبة
            if not all(k in data for k in ['patient_id', 'doctor_id', 'date', 'time']):
                return jsonify({'error': 'بيانات ناقصة'}), 400
            
            # إنشاء الموعد
            with app.app_context():
                appointment = Appointment(
                    patient_id=data['patient_id'],
                    doctor_id=data['doctor_id'],
                    date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
                    time=datetime.strptime(data['time'], '%H:%M').time(),
                    status=data.get('status', 'مجدول'),
                    notes=data.get('notes', '')
                )
                
                db.session.add(appointment)
                db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'تم إضافة الموعد بنجاح',
                'id': appointment.id
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500

@app.route('/api/patients', methods=['GET', 'POST'])
def patients_api():
    """API للمرضى"""
    if request.method == 'GET':
        with app.app_context():
            patients = Patient.query.all()
            result = [p.to_dict() for p in patients]
        
        return jsonify(result)
    
    elif request.method == 'POST':
        try:
            data = request.json
            
            if not data.get('full_name') or not data.get('mobile'):
                return jsonify({'error': 'الاسم ورقم الجوال مطلوبان'}), 400
            
            with app.app_context():
                patient = Patient(
                    full_name=data['full_name'],
                    mobile=data['mobile'],
                    date_of_birth=datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date() if data.get('date_of_birth') else None,
                    gender=data.get('gender'),
                    address=data.get('address'),
                    medical_history=data.get('medical_history')
                )
                
                db.session.add(patient)
                db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'تم إضافة المريض بنجاح',
                'id': patient.id
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500

@app.route('/api/patients/<int:patient_id>', methods=['DELETE'])
def delete_patient(patient_id):
    """حذف مريض"""
    try:
        with app.app_context():
            patient = Patient.query.get_or_404(patient_id)
            db.session.delete(patient)
            db.session.commit()
        
        return jsonify({'success': True, 'message': 'تم حذف المريض بنجاح'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/doctors', methods=['GET', 'POST'])
def doctors_api():
    """API للأطباء"""
    if request.method == 'GET':
        with app.app_context():
            doctors = Doctor.query.filter_by(is_active=True).all()
            result = [d.to_dict() for d in doctors]
        
        return jsonify(result)
    
    elif request.method == 'POST':
        try:
            data = request.json
            
            if not data.get('full_name') or not data.get('specialty'):
                return jsonify({'error': 'الاسم والتخصص مطلوبان'}), 400
            
            with app.app_context():
                doctor = Doctor(
                    full_name=data['full_name'],
                    specialty=data['specialty'],
                    mobile=data.get('mobile'),
                    email=data.get('email'),
                    consultation_fee=data.get('consultation_fee', 0.0),
                    is_active=data.get('is_active', True)
                )
                
                db.session.add(doctor)
                db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'تم إضافة الطبيب بنجاح',
                'id': doctor.id
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500

# ==================== Error Handlers ====================

@app.errorhandler(404)
def page_not_found(e):
    """صفحة 404"""
    return jsonify({'error': 'الصفحة غير موجودة', 'status': 404}), 404

# ==================== Main ====================

if __name__ == '__main__':
    print("=" * 60)
    print("🏥 نظام إدارة العيادة الطبية - النسخة 1.0")
    print("=" * 60)
    print("📍 يعمل على: http://localhost:5000")
    print("📊 Dashboard: http://localhost:5000/dashboard")
    print("👥 Patients API: http://localhost:5000/api/patients")
    print("👨‍⚕️ Doctors API: http://localhost:5000/api/doctors")
    print("📅 Appointments API: http://localhost:5000/api/appointments")
    print("=" * 60)
    
    # إنشاء المجلدات المطلوبة
    for folder in ['../static/uploads', '../static/exports', '../data', '../reports']:
        os.makedirs(folder, exist_ok=True)
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
