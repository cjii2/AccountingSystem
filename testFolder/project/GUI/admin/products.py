# -*- coding: utf-8 -*-
"""
GUI/products.py - نسخة محسنة مع حل جميع المشاكل
تم تقسيم الكود إلى ملفات منفصلة في مجلد Storage للتنظيم والصيانة السهلة

الملفات المقسمة:
- Storage/storage_main.py: النافذة الرئيسية والتنقل
- Storage/add_product.py: إضافة المنتجات
- Storage/edit_product.py: تعديل المنتجات
- Storage/delete_product.py: حذف المنتجات
- Storage/view_products.py: عرض وبحث المنتجات
- Storage/statistics.py: الإحصائيات والتقارير
- Storage/tools.py: الأدوات الإضافية
"""

# استيراد النسخة المقسمة الجديدة
from .Storage.storage_main import StorageMainFrame

# للتوافق مع الكود القديم - يمكن استخدام ShowStorageFrame كما هو
ShowStorageFrame = StorageMainFrame