import polib
import os

locales = ['zh_Hant', 'en', 'ms']
base_dir = 'locale'

for locale in locales:
    po_path = os.path.join(base_dir, locale, 'LC_MESSAGES', 'django.po')
    mo_path = os.path.join(base_dir, locale, 'LC_MESSAGES', 'django.mo')
    if os.path.exists(po_path):
        po = polib.pofile(po_path)
        po.save_as_mofile(mo_path)
        print(f"✅ {locale} 编译成功！")
    else:
        print(f"⚠️ 找不到 {po_path}")