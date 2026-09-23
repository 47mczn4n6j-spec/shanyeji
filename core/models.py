from django.db import models


class Category(models.Model):
    name = models.CharField('分类名', max_length=100)

    class Meta:
        verbose_name = '分类'
        verbose_name_plural = '分类'

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='分类'
    )
    name = models.CharField('商品名称', max_length=100)
    slug = models.SlugField('URL 标识', unique=True)
    price = models.DecimalField('价格', max_digits=10, decimal_places=2)
    image = models.ImageField('高清图', upload_to='products/')
    description = models.TextField('商品详情')
    is_featured = models.BooleanField('爆款推荐', default=False)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        verbose_name = '商品'
        verbose_name_plural = '商品'

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField('标题', max_length=200)
    slug = models.SlugField('URL 标识', unique=True)
    cover = models.ImageField('封面图', upload_to='posts/', blank=True, null=True)
    summary = models.TextField('摘要', blank=True)
    content = models.TextField('正文')
    created_at = models.DateTimeField('发布时间', auto_now_add=True)

    class Meta:
        verbose_name = '品牌动态'
        verbose_name_plural = '品牌动态'

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField('姓名', max_length=100)
    email = models.EmailField('邮箱')
    message = models.TextField('留言')
    created_at = models.DateTimeField('提交时间', auto_now_add=True)

    class Meta:
        verbose_name = '联系表单'
        verbose_name_plural = '联系表单'

    def __str__(self):
        return f'{self.name} - {self.email}'