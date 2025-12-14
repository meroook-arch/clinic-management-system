/**
 * JavaScript الرئيسي لنظام إدارة العيادة
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 نظام إدارة العيادة جاهز للعمل!');
    
    // تحديث التاريخ والوقت
    updateDateTime();
    setInterval(updateDateTime, 60000); // كل دقيقة
    
    // معالجة النماذج
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', handleFormSubmit);
    });
});

function updateDateTime() {
    const now = new Date();
    const dateElement = document.getElementById('current-date');
    const timeElement = document.getElementById('current-time');
    
    if (dateElement) {
        dateElement.textContent = now.toLocaleDateString('ar-SA');
    }
    
    if (timeElement) {
        timeElement.textContent = now.toLocaleTimeString('ar-SA');
    }
}

function handleFormSubmit(e) {
    e.preventDefault();
    console.log('تم إرسال النموذج:', e.target.id || e.target.className);
    
    // هنا يمكنك إضافة AJAX لإرسال البيانات
    alert('تم حفظ البيانات بنجاح!');
}

// وظيفة لعرض رسالة
function showMessage(message, type = 'success') {
    const messageDiv = document.createElement('div');
    messageDiv.className = lert alert-;
    messageDiv.textContent = message;
    
    document.body.prepend(messageDiv);
    
    setTimeout(() => {
        messageDiv.remove();
    }, 3000);
}

// وظيفة لتنسيق التاريخ
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('ar-SA', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}
