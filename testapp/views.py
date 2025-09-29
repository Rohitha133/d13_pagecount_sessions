from django.shortcuts import render

def page_cnt_view(request):
    print(request.COOKIES)
    cnt=request.session.get('cnt',0)
    cnt+=1
    request.session['cnt']=cnt
    print(request.session.get_expiry_age(),"seconds")
    request.session.set_expiry(60)
    print(request.session.get_expiry_date())
    return render(request,'testapp/pagecnt.html',{'cnt':cnt})