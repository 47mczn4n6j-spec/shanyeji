from modeltranslation.translator import register, TranslationOptions
from .models import Category, Product, Post

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    # 商品名称、商品详情需要翻译
    # 注意：slug（URL标识）不建议翻译，因为会导致 URL 在不同语言下不一致，容易产生死链
    fields = ('name', 'description')

@register(Post)
class PostTranslationOptions(TranslationOptions):
    # 标题、摘要、正文需要翻译
    fields = ('title', 'summary', 'content')