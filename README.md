# مكتبة mr_proper للغة APL

مكتبة mr_proper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mr_proper`.

## التثبيت

```
عمار مكتبة تحميل mr_proper
```

أو من داخل مشروعك:

```apl
استورد mr_proper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mr_proper`، فلازم تكون متسطبة:

```
pip install mr-proper
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 25، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مر_بروبير_بوبليك_ابي_هل_فونكتيون_بور` | `mr_proper.public_api.is_function_pure` | دالة |
| `مر_بروبير_بور_فاليداتورس_نوت_موتاتيس_ارجس` | `mr_proper.pure_validators.not_mutates_args` | دالة |
| `مر_بروبير_بور_فاليداتورس_نوت_وسيس_سيلف_ور_كلاس_فارس` | `mr_proper.pure_validators.not_uses_self_or_class_vars` | دالة |
| `مر_بروبير_بور_فاليداتورس_نوت_يملك_فوربيدين_ارجومينتس_أنواع` | `mr_proper.pure_validators.not_has_forbidden_arguments_types` | دالة |
| `مر_بروبير_بور_فاليداتورس_نوت_يملك_لوكال_يمبورتس` | `mr_proper.pure_validators.not_has_local_imports` | دالة |
| `مر_بروبير_بور_فاليداتورس_وسيس_فقط_ارجس_اند_لوكال_فارس` | `mr_proper.pure_validators.uses_only_args_and_local_vars` | دالة |
| `مر_بروبير_بور_فاليداتورس_يملك_ريتورنس` | `mr_proper.pure_validators.has_returns` | دالة |
| `مر_بروبير_بور_فاليداتورس_يملك_نو_بلاكليستيد_كالس` | `mr_proper.pure_validators.has_no_blacklisted_calls` | دالة |
| `مر_بروبير_مين_تشيك_ملف` | `mr_proper.main.check_file` | دالة |
| `مر_بروبير_وتيلس_است_بور_جلب_اسم_يمبورت_مسار` | `mr_proper.utils.ast_pure.get_name_import_path` | دالة |
| `مر_بروبير_وتيلس_است_بور_جلب_فونكديف_حسب` | `mr_proper.utils.ast_pure.get_funcdef_by` | دالة |
| `مر_بروبير_وتيلس_است_بور_جلب_ملف_مسار_حسب` | `mr_proper.utils.ast_pure.get_file_path_by` | دالة |
| `مر_بروبير_وتيلس_است_بور_جلب_نوت_بور_ينتيرنال_كالس` | `mr_proper.utils.ast_pure.get_not_pure_internal_calls` | دالة |
| `مر_بروبير_وتيلس_است_بور_يكستراكت_يمبورت_معلومات_فروم_يمبورت_نود` | `mr_proper.utils.ast_pure.extract_import_info_from_import_node` | دالة |
| `مر_بروبير_وتيلس_است_بور_ينتيتي_يمبورت_معلومات` | `mr_proper.utils.ast_pure.EntityImportInfo` | دالة |
| `مر_بروبير_وتيلس_است_جلب_است_تري` | `mr_proper.utils.ast.get_ast_tree` | دالة |
| `مر_بروبير_وتيلس_است_جلب_فول_يمبورت_باثيس` | `mr_proper.utils.ast.get_full_import_pathes` | دالة |
| `مر_بروبير_وتيلس_است_جلب_كل_جلوبال_يمبورت_نوديس` | `mr_proper.utils.ast.get_all_global_import_nodes` | دالة |
| `مر_بروبير_وتيلس_است_جلب_كل_فونكديفس_فروم` | `mr_proper.utils.ast.get_all_funcdefs_from` | دالة |
| `مر_بروبير_وتيلس_است_جلب_لوكال_فار_ناميس_فروم_فونكديف` | `mr_proper.utils.ast.get_local_var_names_from_funcdef` | دالة |
| `مر_بروبير_وتيلس_است_جلب_لوكال_فار_ناميس_فروم_لوب` | `mr_proper.utils.ast.get_local_var_names_from_loop` | دالة |
| `مر_بروبير_وتيلس_است_جلب_نوديس_فروم_فونكديف_بودي` | `mr_proper.utils.ast.get_nodes_from_funcdef_body` | دالة |
| `مر_بروبير_وتيلس_است_ضبط_بارينتس` | `mr_proper.utils.ast.set_parents` | دالة |
| `مر_بروبير_وتيلس_است_هل_يمبورتيد_فروم_ستدليب` | `mr_proper.utils.ast.is_imported_from_stdlib` | دالة |
| `مر_بروبير_وتيلس_بيثون_نامينج_هل_بيثون_كلاس_اسم` | `mr_proper.utils.python_naming.is_python_class_name` | دالة |
| `مر_بروبير_إعداد_تارجيت_بيثون_فيرسيون` | `mr_proper.config.TARGET_PYTHON_VERSION` | ثابت |
| `مر_بروبير_وتيلس_است_تارجيت_بيثون_فيرسيون` | `mr_proper.utils.ast.TARGET_PYTHON_VERSION` | ثابت |
