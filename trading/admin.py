from django.contrib import admin
from .models import (
    Stock,Mutualfund,Personalfin,Future,
    AboutChoose,AboutContent1,AboutContent2,
    BlogContent1,Homecontent4,Homecontent1,
    Homecontent2,Homecontent3,Homecontent5,
    Homecontent6,Homecontent7,Partnercontent1,Partnercontent2,
    Logincontent,Registercontent,
    )

# Register your models here.
@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display=('image','heading','published')

@admin.register(BlogContent1)
class BlogAdmin(admin.ModelAdmin):
    list_display=('image','heading1','heading2')

@admin.register(Mutualfund)
class MutualAdmin(admin.ModelAdmin):
    list_display=('image','heading','published')

@admin.register(Personalfin)
class PersonalAdmin(admin.ModelAdmin):
    list_display=('image','heading','published')

@admin.register(Future)
class FutureAdmin(admin.ModelAdmin):
    list_display=('image','heading','published')


# aboutpage

@admin.register(AboutChoose)
class AboutAdmin1(admin.ModelAdmin):
    list_display=('image','heading')

@admin.register(AboutContent1)
class AboutAdmin2(admin.ModelAdmin):
    list_display=('image','heading')

@admin.register(AboutContent2)
class AboutAdmin3(admin.ModelAdmin):
    list_display=('image','heading')


# Homepage

@admin.register(Homecontent4)
class HomeAdmin4(admin.ModelAdmin):
    list_display=('image','image1','image2','image3','image4')


@admin.register(Homecontent5)
class HomeAdmin5(admin.ModelAdmin):
    list_display=('image',)


@admin.register(Homecontent6)
class HomeAdmin6(admin.ModelAdmin):
    list_display=('image',)


@admin.register(Homecontent1)
class HomeAdmin1(admin.ModelAdmin):
    list_display=('image','heading1','heading2')


@admin.register(Homecontent2)
class HomeAdmin2(admin.ModelAdmin):
    list_display=('image','heading1','heading2')


@admin.register(Homecontent3)
class HomeAdmin3(admin.ModelAdmin):
    list_display=('image','heading1','heading2')


@admin.register(Homecontent7)
class HomeAdmin7(admin.ModelAdmin):
    list_display=('image','heading1','heading2')



# partnerpage

@admin.register(Partnercontent1)
class PartnerAdmin1(admin.ModelAdmin):
    list_display=('image',)

@admin.register(Partnercontent2)
class PartnerAdmin2(admin.ModelAdmin):
    list_display=('image','heading1','heading2')



#loginpage

@admin.register(Logincontent)
class LoginAdmin(admin.ModelAdmin):
    list_display=('image',)


@admin.register(Registercontent)
class RegisterAdmin(admin.ModelAdmin):
    list_display=('image',)