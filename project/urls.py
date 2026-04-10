from django.contrib import admin
from django.urls import path
from django.http import HttpRequest, HttpResponse



def info(response:HttpRequest):
    return HttpResponse('<h2 style="color: red; text-align:center">Samandar Abdurahimov</h2>')
def telegram(response:HttpRequest):
    return HttpResponse('<h2> <a href="https://t.me/abay_pg"> Tg manzil<a/></h2>')
def address(response:HttpRequest):
    return HttpResponse('<h2 style="color: #0e5423;">Fergana Shifokorlar 14A/82</h2>')
def email(response: HttpRequest):
    return HttpResponse('<h2 style="color:green">Email: samandarabdurahimov0707@gmail.com</h2>')
def phone(response:HttpRequest):
    return HttpResponse('+9989-94-032-77-79')
def curs(response:HttpRequest):
    return HttpResponse('<h1 style="color:#540e4d">Pythin Django</h1>')
def insta(response: HttpRequest):
    return HttpResponse('<h1 style="color:#540e38; text-align:center;"><a href="https://instagram.com/abdurakhimov_c">Instagram</a></h1>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', info),
    path('telegram', telegram),
    path('manzil', address),
    path('telefon', phone),
    path('kurs', curs),
    path('instagram', insta),


]



