#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
إضافة صفحة المرضى إلى التطبيق
"""

import re
from pathlib import Path

def add_patients_route():
    """إضافة صفحة المرضى إلى app.py"""
    file_path = Path('src/app.py')
    
    if not file_path.exists():
        print("❌ ملف app.py غير موجود")
        return
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. إضافة route للمرضى بعد dashboard
    dashboard_pattern = r"(@app\.route\('/dashboard'\)\s+def dashboard\(\):.*?\n)"
    
    patients_route = '''
@app.route('/patients')
def patients_page():
    """صفحة المرضى"""
    return render_template('patients.html')
'''
    
    # البحث وإضافة route المرضى
    if '@app.route(\'/patients\')' not in content:
        content = re.sub(
            dashboard_pattern, 
            r'\1' + patients_route, 
            content, 
            flags=re.DOTALL
        )
        print("✅ تم إضافة route المرضى")
    else:
        print("ℹ️ route المرضى موجود بالفعل")
    
    # 2. إضافة API لحذف المرضى
    patients_api_pattern = r"(@app\.route\('/api/patients', methods=\['GET', 'POST'\]\)\s+def patients_api\(\):.*?\n)"
    
    delete_patient_api = '''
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
'''
    
    # البحث وإضافة API الحذف
    if '@app.route(\'/api/patients/<int:patient_id>\'' not in content:
        # إضافة بعد patients_api
        content = re.sub(
            r"(def patients_api\(\):.*?\n)(?=\n@app\.route|\ndef |\nif __name__)",
            r'\1' + delete_patient_api + '\n',
            content,
            flags=re.DOTALL
        )
        print("✅ تم إضافة API حذف المرضى")
    else:
        print("ℹ️ API حذف المرضى موجود بالفعل")
    
    # حفظ الملف
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("🎉 تم تحديث app.py بنجاح!")

if __name__ == '__main__':
    add_patients_route()
