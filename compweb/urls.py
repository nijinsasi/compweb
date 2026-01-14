"""
URL configuration for compweb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from comapp import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
# path('e1',views.ihh),
#     path('',views.index),
path('oo',views.index),
# path('e',views.ok)
path('a',views.additem),
# path('',views.compindex),
path('qw',views.login),
path('',views.pr),
    path('p',views.indexenter),
path('add',views.add),
path('si',views.signup),
path('load more',views.load_more),
path('sign up',views.sign_up),
path('home2',views.home2),
path('nextpage',views.nextpage),
path('product',views.product),
path('sign',views.sign),
path('veryfy/',views.veryfy),
path('fo',views.fo),
path('latestlaptop',views.latestlaptop),
# path('iud',views.profile),
path('forgottenpassword',views.forgottenpassword),
path('l',views.dub),
path('back',views.back),

path('doo5',views.doo),
# path('kkr',views.kkr),
path('pin',views.pin),
path('what',views.what),
path('mypin',views.mypin),
path('pad',views.pad),
path('ab',views.ab),
path('lop',views.lop),
path('filtercomp/<str:a>',views.filtercomp),
path('filterrate/<int:a>/<int:b>',views.filterrate),
path('update_pas',views.update_pas),
# path('pr_det',views.pr_det),
path('update_profile',views.update_profile),
path('update_user/<str:a>',views.update_user),

path('adout',views.adout),
path('logocart',views.logocart),
path('delete_user/<str:u>',views.delete_user),
path('con',views.con),
path('ijb',views.admin_template),
path('admin_profile',views.admin_profile_show),
path('delete_product/<int:a>',views.delete_product),
path('shop',views.shop),
path('adminpay/<str:a>/<int:b>/<str:c>/<int:d>',views.adminpay),

path('admin_paymentform_real',views.admin_payment_form_real),
path('admin_oay',views.admin_pay),
path('table_admin',views.table_admin_dash),
path('tad',views.table_admin),
path('dash',views.dash),
path('upload',views.upload1),
path('hp/<int:a>',views.hp),
path('msg_update',views.msg_update),
path('sent_reply',views.sent_reply),
path('war',views.war_email),
path('error_email',views.error_email),
path('nomail',views.nomail),
path('lg',views.lg),
path('lm',views.l),
path('fps',views.fogotton),
path('1',views.one),
path('buyadd/', views.buyadd),
# path('ac', views.myacc),
path('ee/', views.shoping_cart),
path('oiu',views.logout),
path('prof',views.prof),
path('mkl',views.mkl),
path('deletewish',views.deletewish),
path('myacc',views.myacc),
path('search',views.search),
# path('poi',views.uooo),
path('delete/',views.delete),
    path("cart",views.show_cart),
path("show_wish",views.show_wish),
path("wish/<int:i>",views.wish),
path("w",views.indexok),
path("cancelord",views.cancelord),

path("showcart",views.show_cart),
path("buyadd/", views.buyadd),
# path('/update_total/', views.update_total),
path('update_total/', views.update_total, name='update_total'),
path("ty/", views.ty),
path("profile", views.profile),
path("Women/<str:women>", views.women),
path('filter/<int:c>', views.pr),
path('plus/<int:c>', views.plus),
path('minus/<int:c>', views.minus),
path('additem',views.total),
path('py',views.py),
path('fil',views.fil),
path('filt/<str:a>',views.filt),

path('msg_rating',views.msg_rewev),
path('payment-form',views.paymenthtml),
    path('admi',views.adminpage),
path('adminpage',views.adminpage),
path('payment-form_real',views.payment)


]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)