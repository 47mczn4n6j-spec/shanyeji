from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from django.conf import settings

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
    path('admin/', admin.site.urls),
]

urlpatterns += i18n_patterns(
    path('', include('core.urls')),
)

# ---------------- 媒体文件服务 ----------------
# 本地开发（DEBUG=True）：用 static() 提供 /media/
# 生产（Render 免费版，无 Nginx）：settings.SERVE_MEDIA=True 时由 Django 直接
# 提供 /media/ 商品图片。注意 Django 6.x 的 static() 在 DEBUG=False 下会返回空
# 列表，因此这里显式使用 django.views.static.serve（仅适合低流量演示站点）。
if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
elif getattr(settings, 'SERVE_MEDIA', False):
    from django.urls import re_path
    from django.views.static import serve
    urlpatterns += [
        re_path(
            r'^media/(?P<path>.*)$',
            serve,
            {'document_root': settings.MEDIA_ROOT},
        )
    ]
