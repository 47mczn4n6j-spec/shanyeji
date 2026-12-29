import os
import django
import time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shanyaiji_project.settings')
django.setup()

from core.models import Product, Post
from deep_translator import MyMemoryTranslator 

def translate_text(text, target_lang):
    if not text:
        return ""
    
    # 建立一个映射表，把简写变成 MyMemory 认识的全称
    lang_map = {
        'en': 'en-GB',
        'ms': 'ms-MY',
        'zh-TW': 'zh-TW'
    }
    real_target = lang_map.get(target_lang, target_lang)
    
    try:
        # 增加一点超时时间，防止网络卡住
        translator = MyMemoryTranslator(source='zh-CN', target=real_target)
        result = translator.translate(text)
        time.sleep(1) # 每次翻译完停顿1秒，防止被服务器拉黑
        return result
    except Exception as e:
        print(f"翻译失败: {e}")
        return text

print("开始强制自动翻译（覆盖旧数据）...")

# 1. 翻译商品
for p in Product.objects.all():
    if p.name_zh_hans:
        print(f"正在翻译商品 {p.id} 名称...")
        p.name_en = translate_text(p.name_zh_hans, 'en')
        p.name_zh_hant = translate_text(p.name_zh_hans, 'zh-TW')
        p.name_ms = translate_text(p.name_zh_hans, 'ms')
        
    if p.description_zh_hans:
        print(f"正在翻译商品 {p.id} 描述...")
        p.description_en = translate_text(p.description_zh_hans, 'en')
        p.description_zh_hant = translate_text(p.description_zh_hans, 'zh-TW')
        p.description_ms = translate_text(p.description_zh_hans, 'ms')
    p.save()

# 2. 翻译文章/动态
for post in Post.objects.all():
    if post.title_zh_hans:
        print(f"正在翻译文章 {post.id} 标题...")
        post.title_en = translate_text(post.title_zh_hans, 'en')
        post.title_zh_hant = translate_text(post.title_zh_hans, 'zh-TW')
        post.title_ms = translate_text(post.title_zh_hans, 'ms')
    if post.summary_zh_hans:
         print(f"正在翻译文章 {post.id} 摘要...")
         post.summary_en = translate_text(post.summary_zh_hans, 'en')
         post.summary_zh_hant = translate_text(post.summary_zh_hans, 'zh-TW')
         post.summary_ms = translate_text(post.summary_zh_hans, 'ms')
    if post.content_zh_hans:
         print(f"正在翻译文章 {post.id} 内容...")
         post.content_en = translate_text(post.content_zh_hans, 'en')
         post.content_zh_hant = translate_text(post.content_zh_hans, 'zh-TW')
         post.content_ms = translate_text(post.content_zh_hans, 'ms')
    post.save()

print("强制翻译完成！快去刷新网页看看吧！")