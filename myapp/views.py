from django.shortcuts import render, redirect

# Create your views here.
from django.db.models import Max
from .models import user_login

from django.db.models import Count
from .models import user_details, panchayat_applications, panchayat_user_messages, ward_user_messages
from .models import ward_member_details, panchayat_news, ward_news
from .models import state_settings, district_settings, block_settings, panchayat_settings

def index(request):
    return render(request, './myapp/index.html')


def about(request):
    return render(request, './myapp/about.html')


def contact(request):
    return render(request, './myapp/contact.html')


##########Ajax Pages##############
from .models import district_settings
def district_list_view(request):
    state_id = int(request.GET.get('state_id'))
    print('state_id',state_id)
    d_l = district_settings.objects.filter(state_id=state_id)
    context = {'state_id':state_id,'district_list':d_l}
    return render(request, './myapp/district_list_view.html',context)

from .models import block_settings
def block_list_view(request):
    district_id = int(request.GET.get('district_id'))
    print('district_id',district_id)
    b_l = block_settings.objects.filter(district_id=district_id)
    context = {'district_id':district_id,'block_list':b_l}
    return render(request, './myapp/block_list_view.html',context)

from .models import panchayat_settings
def panchayat_list_view(request):
    block_id = int(request.GET.get('block_id'))
    print('block_id',block_id)
    p_l = panchayat_settings.objects.filter(block_id=block_id)
    context = {'block_id':block_id,'panchayat_list':p_l}
    return render(request, './myapp/panchayat_list_view.html',context)

############# ADMIN #######################
def login_view(request, role):

    msg = ""

    if request.method == "POST":

        un = request.POST.get("un")
        pwd = request.POST.get("pwd")

        ul = user_login.objects.filter(
            uname=un,
            passwd=pwd,
            u_type=role
        )

        if ul.exists():
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return redirect('index')
        else:
            msg = "Invalid credentials"

    return render(request,
                  "myapp/login.html",
                  {"role": role, "msg": msg})
    
def admin_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')

        ul = user_login.objects.filter(uname=un, passwd=pwd, u_type='admin')

        if len(ul) == 1:
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return redirect('admin_home')   # ✅ here
        else:
            msg = '<h1> Invalid Uname or Password !!!</h1>'
            return render(request, './myapp/admin_login.html', {'msg1': msg})
    else:
        return render(request, './myapp/admin_login.html', {'msg1': ''})


def admin_home(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    else:
        context = {
            "state_count": state_settings.objects.count(),
            "district_count": district_settings.objects.count(),
            "block_count": block_settings.objects.count(),
            "panchayat_count": panchayat_settings.objects.count(),
        }
        return render(request, './myapp/admin_home.html', context)


def admin_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return admin_login(request)
    else:
        return admin_login(request)

def admin_changepassword(request):
    if request.method == 'POST':
        opasswd = request.POST.get('opasswd')
        npasswd = request.POST.get('npasswd')
        cpasswd = request.POST.get('cpasswd')
        uname = request.session['user_name']
        try:
            ul = user_login.objects.get(uname=uname,passwd=opasswd,u_type='admin')
            if ul is not None:
                ul.passwd=npasswd
                ul.save()
                context = {'msg': 'Password Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Err Not Changed'}
            return render(request, './myapp/admin_changepassword.html', context)
    else:
        context = {'msg': ''}
        return render(request, './myapp/admin_changepassword.html', context)

from .models import state_settings
def admin_state_settings_add(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':

        state_name = request.POST.get('state_name')
        state_code = request.POST.get('state_code')

        sd = state_settings(state_name=state_name, state_code=state_code)
        sd.save()
        context = {'msg': 'Record Added'}
        return render(request, './myapp/admin_state_settings_add.html', context)
    else:
        return render(request, './myapp/admin_state_settings_add.html')

def admin_state_settings_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        state_name = request.POST.get('state_name')
        state_code = request.POST.get('state_code')

        sd = state_settings.objects.get(id=int(s_id))

        sd.state_name = state_name
        sd.state_code = state_code
        sd.save()
        msg = 'Record Updated'
        sd_l = state_settings.objects.all()
        context = {'state_list': sd_l, 'msg': msg}
        return render(request, './myapp/admin_state_settings_view.html', context)
    else:
        id = request.GET.get('id')
        sd = state_settings.objects.get(id=int(id))
        context = {'state_name':sd.state_name,'state_code':sd.state_code,'s_id':sd.id}
        return render(request, './myapp/admin_state_settings_edit.html',context)

def admin_state_settings_delete(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    id = request.GET.get('id')
    print('id = '+id)
    sd = state_settings.objects.get(id=int(id))
    sd.delete()
    msg = 'Record Deleted'
    sd_l = state_settings.objects.all()
    context = {'state_list': sd_l,'msg':msg}
    return render(request, './myapp/admin_state_settings_view.html',context)

def admin_state_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    sd_l = state_settings.objects.all()
    context = {'state_list':sd_l}
    return render(request, './myapp/admin_state_settings_view.html',context)

from .models import district_settings
def admin_district_settings_add(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        state_id = int(request.POST.get('state_id'))
        district_name = request.POST.get('district_name')
        district_code = request.POST.get('district_code')

        dd = district_settings(state_id=state_id, district_name=district_name, district_code=district_code)
        dd.save()
        context = {'state_id':state_id,'msg': 'Record Added'}
        return render(request, './myapp/admin_district_settings_add.html', context)
    else:
        state_id = int(request.GET.get('state_id'))
        context = {'state_id': state_id, 'msg': ''}
        return render(request, './myapp/admin_district_settings_add.html', context)

def admin_district_settings_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        state_id = int(request.POST.get('state_id'))
        district_name = request.POST.get('district_name')
        district_code = request.POST.get('district_code')

        dd = district_settings.objects.get(id=int(s_id))

        dd.district_name = district_name
        dd.district_code = district_code
        dd.save()
        msg = 'Record Updated'
        dd_l = district_settings.objects.all()
        context = {'district_list': dd_l, 'msg': msg,'state_id': state_id}
        return render(request, './myapp/admin_district_settings_view.html', context)
    else:
        id = request.GET.get('id')
        state_id = int(request.GET.get('state_id'))
        dd = district_settings.objects.get(id=int(id))
        context = {'district_name':dd.district_name,'district_code':dd.district_code,
                   's_id':dd.id,'state_id': state_id}
        return render(request, './myapp/admin_district_settings_edit.html',context)

def admin_district_settings_delete(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    id = request.GET.get('id')
    print('id = '+id)
    state_id = int(request.GET.get('state_id'))
    dd = district_settings.objects.get(id=int(id))
    dd.delete()
    msg = 'Record Deleted'
    dd_l = district_settings.objects.filter(state_id=state_id)
    context = {'district_list': dd_l,'msg':msg,'state_id': state_id}
    return render(request, './myapp/admin_district_settings_view.html',context)

def admin_district_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    state_id = int(request.GET.get('state_id'))
    dd_l = district_settings.objects.filter(state_id=state_id)
    context = {'district_list':dd_l,'state_id': state_id}
    return render(request, './myapp/admin_district_settings_view.html',context)

from .models import block_settings
def admin_block_settings_add(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        district_id = int(request.POST.get('district_id'))
        block_name = request.POST.get('block_name')
        block_code = request.POST.get('block_code')

        bd = block_settings(district_id=district_id, block_name=block_name, block_code=block_code)
        bd.save()
        context = {'district_id':district_id,'msg': 'Record Added'}
        return render(request, './myapp/admin_block_settings_add.html', context)
    else:
        district_id = int(request.GET.get('district_id'))
        context = {'district_id': district_id, 'msg': ''}
        return render(request, './myapp/admin_block_settings_add.html', context)

def admin_block_settings_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        district_id = int(request.POST.get('district_id'))
        block_name = request.POST.get('block_name')
        block_code = request.POST.get('block_code')

        bd = block_settings.objects.get(id=int(s_id))

        bd.block_name = block_name
        bd.block_code = block_code
        bd.save()
        msg = 'Record Updated'
        bd_l = block_settings.objects.filter(district_id=district_id)
        context = {'block_list': bd_l, 'msg': msg,'district_id': district_id}
        return render(request, './myapp/admin_block_settings_view.html', context)
    else:
        id = request.GET.get('id')
        district_id = int(request.GET.get('district_id'))
        bd = block_settings.objects.get(id=int(id))
        context = {'block_name':bd.block_name,'block_code':bd.block_code,
                   's_id':bd.id,'district_id': district_id}
        return render(request, './myapp/admin_block_settings_edit.html',context)

def admin_block_settings_delete(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    id = request.GET.get('id')
    print('id = '+id)
    district_id = int(request.GET.get('district_id'))
    bd = block_settings.objects.get(id=int(id))
    bd.delete()
    msg = 'Record Deleted'
    bd_l = block_settings.objects.filter(district_id=district_id)
    context = {'block_list': bd_l,'msg':msg,'district_id': district_id}
    return render(request, './myapp/admin_block_settings_view.html',context)

def admin_block_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    district_id = int(request.GET.get('district_id'))
    bd_l = block_settings.objects.filter(district_id=district_id)
    context = {'block_list':bd_l,'district_id': district_id}
    return render(request, './myapp/admin_block_settings_view.html',context)

from .models import panchayat_settings
def admin_panchayat_settings_add(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':

        block_id = int(request.POST.get('block_id'))
        panchayat_name = request.POST.get('panchayat_name')
        panchayat_code = request.POST.get('panchayat_code')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        pre_name = request.POST.get('pre_name')
        pre_contact = request.POST.get('pre_contact')
        pre_email = request.POST.get('pre_email')
        sec_name = request.POST.get('sec_name')
        sec_contact = request.POST.get('sec_contact')
        sec_email = request.POST.get('sec_email')
        ward_count = request.POST.get('ward_count')
        status = 'ok'
        uname = panchayat_code
        password ='1234'
        ul = user_login(uname=uname, passwd=password, u_type='panchayat')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        pd = panchayat_settings(block_id=block_id,user_id=user_id,panchayat_name=panchayat_name,
                                panchayat_code=panchayat_code,addr=addr,pin=pin,pre_name=pre_name,
                                pre_contact=pre_contact,pre_email=pre_email,sec_name=sec_name,
                                sec_contact=sec_contact,sec_email=sec_email,ward_count=ward_count,
                                status=status)
        pd.save()
        context = {'block_id':block_id,'msg': 'Record Added'}
        return render(request, './myapp/admin_panchayat_settings_add.html', context)
    else:
        block_id = int(request.GET.get('block_id'))
        context = {'block_id': block_id, 'msg': ''}
        return render(request, './myapp/admin_panchayat_settings_add.html', context)


def admin_panchayat_settings_add2(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':

        state_id = int(request.POST.get('state_id'))
        district_id = int(request.POST.get('district_id'))
        block_id = int(request.POST.get('block_id'))
        panchayat_name = request.POST.get('panchayat_name')
        panchayat_code = request.POST.get('panchayat_code')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        pre_name = request.POST.get('pre_name')
        pre_contact = request.POST.get('pre_contact')
        pre_email = request.POST.get('pre_email')
        sec_name = request.POST.get('sec_name')
        sec_contact = request.POST.get('sec_contact')
        sec_email = request.POST.get('sec_email')
        ward_count = request.POST.get('ward_count')
        status = 'ok'
        uname = panchayat_code
        password ='1234'
        ul = user_login(uname=uname, passwd=password, u_type='panchayat')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        pd = panchayat_settings(block_id=block_id,user_id=user_id,panchayat_name=panchayat_name,
                                panchayat_code=panchayat_code,addr=addr,pin=pin,pre_name=pre_name,
                                pre_contact=pre_contact,pre_email=pre_email,sec_name=sec_name,
                                sec_contact=sec_contact,sec_email=sec_email,ward_count=ward_count,
                                status=status)
        pd.save()
        sd = state_settings.objects.all()
        context = {'state_list':sd,'msg': 'Record Added'}
        return render(request, './myapp/admin_panchayat_settings_add2.html', context)
    else:
        sd = state_settings.objects.all()
        context = {'state_list': sd, 'msg': ''}
        return render(request, './myapp/admin_panchayat_settings_add2.html', context)

def admin_panchayat_settings_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        block_id = int(request.POST.get('block_id'))
        panchayat_name = request.POST.get('panchayat_name')
        panchayat_code = request.POST.get('panchayat_code')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        pre_name = request.POST.get('pre_name')
        pre_contact = request.POST.get('pre_contact')
        pre_email = request.POST.get('pre_email')
        sec_name = request.POST.get('sec_name')
        sec_contact = request.POST.get('sec_contact')
        sec_email = request.POST.get('sec_email')
        ward_count = request.POST.get('ward_count')

        pd = panchayat_settings.objects.get(id=int(s_id))

        pd.panchayat_name = panchayat_name
        pd.panchayat_code = panchayat_code
        pd.addr = addr
        pd.pin = pin
        pd.pre_name = pre_name
        pd.pre_contact = pre_contact
        pd.pre_email = pre_email
        pd.sec_name = sec_name
        pd.sec_contact = sec_contact
        pd.sec_email = sec_email
        pd.ward_count = ward_count

        pd.save()
        msg = 'Record Updated'
        pd_l = panchayat_settings.objects.filter(block_id=block_id)
        context = {'panchayat_list': pd_l, 'msg': msg,'block_id': block_id}
        return render(request, './myapp/admin_panchayat_settings_view.html', context)
    else:
        id = request.GET.get('id')
        block_id = int(request.GET.get('block_id'))
        pd = panchayat_settings.objects.get(id=int(id))
        context = {'pd':pd,'s_id':pd.id,'block_id': block_id}
        return render(request, './myapp/admin_panchayat_settings_edit.html',context)

def admin_panchayat_settings_delete(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    id = request.GET.get('id')
    print('id = '+id)
    block_id = int(request.GET.get('block_id'))

    pd = panchayat_settings.objects.get(id=int(id))
    user_login.objects.filter(id=pd.user_id).delete()
    pd.delete()
    msg = 'Record Deleted'
    pd_l = panchayat_settings.objects.filter(block_id=block_id)
    context = {'panchayat_list': pd_l,'msg':msg,'block_id': block_id}
    return render(request, './myapp/admin_panchayat_settings_view.html',context)

def admin_panchayat_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    block_id = int(request.GET.get('block_id'))
    pd_l = panchayat_settings.objects.filter(block_id=block_id)
    context = {'panchayat_list':pd_l,'block_id': block_id}
    return render(request, './myapp/admin_panchayat_settings_view.html',context)

def admin_panchayat_settings_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':

        state_id = int(request.POST.get('state_id'))
        district_id = int(request.POST.get('district_id'))
        block_id = int(request.POST.get('block_id'))
        pd_l = panchayat_settings.objects.filter(block_id=block_id)
        context = {'panchayat_list':pd_l,'block_id': block_id}
        return render(request, './myapp/admin_panchayat_settings_view.html',context)

    else:
        sd = state_settings.objects.all()
        context = {'state_list': sd, 'msg': ''}
        return render(request, './myapp/admin_panchayat_settings_search.html', context)


# 13. panchayat_forms - id, form_name, file_path, status
from .models import panchayat_forms
from django.core.files.storage import FileSystemStorage
from project.settings import BASE_DIR
from datetime import datetime
import os
def admin_panchayat_forms_add(request):
    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        
        uploaded_file = request.FILES['document']
        fs = FileSystemStorage()
        file_path = fs.save(uploaded_file.name, uploaded_file)
        form_name = request.POST.get('form_name')
        status='ok'
        pf_obj = panchayat_forms(form_name=form_name, file_path=file_path, status=status)
        pf_obj.save()
        
        context = {'msg': 'Record Added '}
        return render(request, 'myapp/admin_panchayat_forms_add.html',context)
    else:
        
        context = {'msg': ''}
        return render(request, 'myapp/admin_panchayat_forms_add.html',context)

def admin_panchayat_forms_view(request):
    pf_list = panchayat_forms.objects.all()
    context = {'form_list': pf_list, 'msg': ''}
    return render(request, 'myapp/admin_panchayat_forms_view.html', context)

def admin_panchayat_forms_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    pf_obj = panchayat_forms.objects.get(id=int(id))
    pf_obj.delete()
    
    pf_list = panchayat_forms.objects.all()
    context = {'form_list': pf_list, 'msg': ''}
    return render(request, 'myapp/admin_panchayat_forms_view.html', context)


#################################################################################3
############## Public User ####################
from .models import user_details

def user_login_check(request):
    if request.method == 'POST':
        
        user_input = request.POST.get('captcha', '')
        real_captcha = request.session.get('captcha_text', '')
        # if user_input.upper() != real_captcha:
        #     context = {'msg': 'Invalid Captcha'}
        #     return render(request, 'myapp/user_login.html',context)
            
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='user')
        print(len(ul))
        if len(ul) == 1:
            user_obj = ul[0]
            ud = user_details.objects.filter(user_id=user_obj.id).first()
            if ud is None:
                context = {'msg': 'Profile not found. Please contact Panchayat office.'}
                return render(request, 'myapp/user_login.html', context)
            if str(ud.status).lower() != 'ok':
                context = {'msg': 'Your account is pending Ward Member approval.'}
                return render(request, 'myapp/user_login.html', context)

            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/user_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials'}
            return render(request, 'myapp/user_login.html',context)
    else:
        return render(request, 'myapp/user_login.html')


def user_home(request):
    uname = request.session.get('user_name', '')

    panchayat_news_list = []
    ward_news_list = []

    # analytics defaults
    analytics = {
        "ward_member_count": 0,
        "applications_total": 0,
        "applications_pending": 0,
        "applications_open": 0,
        "applications_close": 0,
        "applications_reject": 0,
        "panchayat_messages_count": 0,
        "ward_messages_count": 0,
        "news_total": 0,
    }

    try:
        user_id = int(request.session['user_id'])
        ud = user_details.objects.get(user_id=user_id)

        # Latest news
        panchayat_news_list = panchayat_news.objects.filter(
            panchayat_id=ud.panchayat_id
        ).order_by('-id')[:5]

        ward_news_list = ward_news.objects.filter(
            panchayat_id=ud.panchayat_id,
            ward_no=ud.ward_no
        ).order_by('-id')[:5]

        # Analytics
        analytics["ward_member_count"] = ward_member_details.objects.filter(
            panchayat_id=ud.panchayat_id,
            ward_no=ud.ward_no
        ).count()

        app_qs = panchayat_applications.objects.filter(panchayat_id=ud.panchayat_id)
        analytics["applications_total"] = app_qs.count()
        analytics["applications_pending"] = app_qs.filter(status='pending').count()
        analytics["applications_open"] = app_qs.filter(status='open').count()
        analytics["applications_close"] = app_qs.filter(status='close').count()
        analytics["applications_reject"] = app_qs.filter(status='reject').count()

        analytics["panchayat_messages_count"] = panchayat_user_messages.objects.filter(
            panchayat_id=ud.panchayat_id,
            user_id=user_id
        ).count()

        analytics["ward_messages_count"] = ward_user_messages.objects.filter(
            panchayat_id=ud.panchayat_id,
            user_id=user_id
        ).count()

        analytics["news_total"] = (
            panchayat_news.objects.filter(panchayat_id=ud.panchayat_id).count()
            + ward_news.objects.filter(panchayat_id=ud.panchayat_id).count()
        )

    except Exception as e:
        # keep defaults if any issue
        pass

    context = {
        "uname": uname,
        "panchayat_news_list": panchayat_news_list,
        "ward_news_list": ward_news_list,
        "analytics": analytics,
    }
    return render(request, "./myapp/user_home.html", context)

def user_details_add(request):
    if request.method == 'POST':

        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        email = request.POST.get('email')
        contact = request.POST.get('contact')

        panchayat_id = int(request.POST.get('panchayat_id'))
        house_no = request.POST.get('house_no')
        ward_no = request.POST.get('ward_no')
        district_id = int(request.POST.get('district_id'))
        state_id = int(request.POST.get('state_id'))
        aadhaar_no = request.POST.get('aadhaar_no')


        password = request.POST.get('pwd')
        uname=email
        #status = "new"

        ul = user_login(uname=uname, passwd=password, u_type='user')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        ud = user_details(user_id=user_id,fname=fname, lname=lname, gender=gender, dob=dob,addr=addr, pin=pin,
                          panchayat_id=panchayat_id,house_no=house_no,ward_no=ward_no,district_id=district_id,
                          state_id=state_id,aadhaar_no=aadhaar_no,
                          contact=contact, email=email,status='new' )
        ud.save()

        print(user_id)
        context = {'msg': 'User Registered'}
        return render(request, 'myapp/user_login.html',context)

    else:
        sd = state_settings.objects.all()
        context = {'state_list': sd, 'msg': ''}
        return render(request, 'myapp/user_details_add.html',context)

def user_details_edit(request):
    user_id = int(request.session['user_id'])
    ud = user_details.objects.get(user_id=user_id)

    # helper to build location names
    def build_location(ud):
        state_obj = state_settings.objects.filter(id=ud.state_id).first()
        district_obj = district_settings.objects.filter(id=ud.district_id).first()
        panchayat_obj = panchayat_settings.objects.filter(id=ud.panchayat_id).first()

        block_obj = None
        if panchayat_obj:
            block_obj = block_settings.objects.filter(id=panchayat_obj.block_id).first()

        return {
            "state": (state_obj.state_name if state_obj else "-"),
            "district": (district_obj.district_name if district_obj else "-"),
            "block": (block_obj.block_name if block_obj else "-"),
            "panchayat": (panchayat_obj.panchayat_name if panchayat_obj else "-"),
        }

    if request.method == 'POST':
        ud.fname = request.POST.get('fname')
        ud.lname = request.POST.get('lname')
        ud.gender = request.POST.get('gender')
        ud.dob = request.POST.get('dob')
        ud.addr = request.POST.get('addr')
        ud.pin = request.POST.get('pin')
        ud.contact = request.POST.get('contact')
        ud.email = request.POST.get('email')
        ud.save()

        context = {
            'msg': 'User Details Updated',
            'ud': ud,
            'location': build_location(ud),
        }
        return render(request, 'myapp/user_details_edit.html', context)

    else:
        context = {
            'ud': ud,
            'msg': '',
            'location': build_location(ud),
        }
        return render(request, 'myapp/user_details_edit.html', context)


def user_changepassword(request):
    if request.method == 'POST':
        
        uname = request.session['user_name']
        new_password = request.POST.get('new_password')
        current_password = request.POST.get('current_password')
        print("username:::" + uname)
        print("current_password" + str(current_password))

        try:

            ul = user_login.objects.get(uname=uname, passwd=current_password)

            if ul is not None:
                ul.passwd = new_password  # change field
                ul.save()
                context = {'msg':'Password Changed Successfully'}
                return render(request, './myapp/user_changepassword.html',context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/user_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Not Changed'}
            return render(request, './myapp/user_changepassword.html', context)
    else:
        return render(request, './myapp/user_changepassword.html')



def user_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return user_login_check(request)
    else:
        return user_login_check(request)


def user_ward_news_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    ward_no = ud.ward_no
    wn_l = ward_news.objects.filter(ward_no=ward_no)
    msg =''
    if len(wn_l) == 0:
        msg = 'no news'
    context = {'news_list': wn_l, 'msg': msg}
    return render(request, 'myapp/user_ward_news_view.html', context)

def user_ward_covid_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    ward_no = ud.ward_no
    wn_l = ward_covid.objects.filter(ward_no=ward_no)
    msg =''
    if len(wn_l) == 0:
        msg = 'no data'
    context = {'covid_list': wn_l, 'msg': msg}
    return render(request, 'myapp/user_ward_covid_view.html', context)

def user_panchayat_news_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    pm_l = panchayat_news.objects.filter(panchayat_id=ud.panchayat_id)
    msg =''
    if len(pm_l) == 0:
        msg = 'no news'
    context = {'news_list': pm_l, 'msg': msg}
    return render(request, 'myapp/user_panchayat_news_view.html', context)

def user_ward_member_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return user_login_check(request)

    if request.method == 'POST':
        ward_no = request.POST.get('query')
        user_id = request.session['user_id']
        ud = user_details.objects.get(user_id=int(user_id))
        panchayat_id = ud.panchayat_id

        msg = ''
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id,ward_no__contains=ward_no)
        context = {'member_list': md_l, 'msg': msg}
        return render(request, './myapp/user_ward_member_result.html', context)
    else:
        return render(request, './myapp/user_ward_member_search.html')

from .models import panchayat_user_messages
def user_panchayat_messages_add(request):
    if request.method == 'POST':

        user_id = request.session['user_id']
        title = request.POST.get('title')
        message = request.POST.get('message')
        remarks = 'no remarks'
        rdt = ''
        rtm = ''
        status = ''

        ud = user_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = ud.panchayat_id

        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        pm = panchayat_user_messages(panchayat_id=panchayat_id,user_id=user_id,title=title,
                                     message=message,remarks=remarks,dt=dt,tm=tm,rdt=rdt,
                                     rtm=rtm,status=status)
        pm.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/user_panchayat_messages_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/user_panchayat_messages_add.html',context)

def user_panchayat_messages_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    deleted_count, _ = panchayat_user_messages.objects.filter(
        id=int(id),
        user_id=int(user_id),
        panchayat_id=ud.panchayat_id
    ).delete()
    msg = 'Record deleted' if deleted_count else 'Message not found'
    pm_l = panchayat_user_messages.objects.filter(user_id=int(user_id), panchayat_id=ud.panchayat_id)


    context ={'message_list': pm_l,'msg':msg}
    return render(request,'myapp/user_panchayat_messages_view.html',context)

def user_panchayat_messages_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    pm_l = panchayat_user_messages.objects.filter(user_id=int(user_id),panchayat_id=ud.panchayat_id)
    msg =''
    if len(pm_l) ==0:
        msg = 'No Messages'
    context = {'message_list': pm_l, 'msg': msg}
    return render(request, 'myapp/user_panchayat_messages_view.html', context)

from .models import ward_user_messages
def user_ward_messages_add(request):
    if request.method == 'POST':

        user_id = request.session['user_id']
        title = request.POST.get('title')
        message = request.POST.get('message')
        remarks = 'no remarks'
        rdt = ''
        rtm = ''
        status = ''

        ud = user_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = ud.panchayat_id
        ward_no = ud.ward_no
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        wm = ward_user_messages(panchayat_id=panchayat_id,user_id=user_id,title=title,
                                     message=message,remarks=remarks,dt=dt,tm=tm,rdt=rdt,
                                     rtm=rtm,ward_no=ward_no,status=status)
        wm.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/user_ward_messages_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/user_ward_messages_add.html',context)

def user_ward_messages_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    deleted_count, _ = ward_user_messages.objects.filter(
        id=int(id),
        user_id=int(user_id),
        panchayat_id=ud.panchayat_id,
        ward_no=ud.ward_no
    ).delete()
    msg = 'Record deleted' if deleted_count else 'Message not found'
    pm_l = ward_user_messages.objects.filter(
        user_id=int(user_id),
        panchayat_id=ud.panchayat_id,
        ward_no=ud.ward_no
    )


    context ={'message_list': pm_l,'msg':msg}
    return render(request,'myapp/user_ward_messages_view.html',context)

def user_ward_messages_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    pm_l = ward_user_messages.objects.filter(user_id=int(user_id),panchayat_id=ud.panchayat_id)
    msg =''
    if len(pm_l) ==0:
        msg = 'No Messages'
    context = {'message_list': pm_l, 'msg': msg}
    return render(request, 'myapp/user_ward_messages_view.html', context)


def user_panchayat_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    pd_l = panchayat_settings.objects.filter(id=ud.panchayat_id)
    context = {'panchayat_list':pd_l,'block_id': user_id}
    return render(request, './myapp/user_panchayat_settings_view.html',context)

def user_panchayat_forms_view(request):
    pf_list = panchayat_forms.objects.all()
    context = {'form_list': pf_list, 'msg': ''}
    return render(request, 'myapp/user_panchayat_forms_view.html', context)


# 18. panchayat_applications - id, panchayat_id, user_id, form_id, file_path, dt, tm, status
from .models import panchayat_applications
from django.core.files.storage import FileSystemStorage
from project.settings import BASE_DIR
from datetime import datetime
import os
def user_panchayat_applications_add(request):
    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        ud = user_details.objects.get(user_id=int(user_id))
        panchayat_id=ud.panchayat_id

        uploaded_file = request.FILES['document']
        fs = FileSystemStorage()
        file_path = fs.save(uploaded_file.name, uploaded_file)
        form_id = int(request.POST.get('form_id'))
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        status='pending'
        pa_obj = panchayat_applications(panchayat_id=panchayat_id,user_id=int(user_id), form_id=form_id,file_path=file_path, dt=dt, tm=tm, status=status)
        pa_obj.save()
        pf_list = panchayat_forms.objects.all()
        context = {'msg': 'Record Added ', 'form_list': pf_list}
        return render(request, 'myapp/user_panchayat_applications_add.html',context)
    else:
        
        pf_list = panchayat_forms.objects.all()
        context = {'msg': '', 'form_list': pf_list}
        return render(request, 'myapp/user_panchayat_applications_add.html',context)

def user_panchayat_applications_view(request):
    user_id = int(request.session['user_id'])
    ud = user_details.objects.get(user_id=int(user_id))
    panchayat_id=ud.panchayat_id
    pa_list = panchayat_applications.objects.filter(user_id=user_id)
    pf_list = panchayat_forms.objects.all()
    context = {'application_list': pa_list, 'msg': '','form_list': pf_list}
    return render(request, 'myapp/user_panchayat_applications_view.html', context)


# 15. user_edu_qualification - id, user_id, course, institution, university, percentile, year, status
from .models import user_edu_qualification
def user_edu_qualification_add(request):
    if request.method == 'POST':

        user_id = request.session['user_id']
        course = request.POST.get('course')
        institution = request.POST.get('institution')
        university = request.POST.get('university')
        percentile = request.POST.get('percentile')
        
        year = request.POST.get('year')
        status = 'new'

        ud = user_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = ud.panchayat_id
        ward_no = ud.ward_no
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        ued_obj = user_edu_qualification(user_id=int(user_id), course=course, 
                                    institution=institution, university=university, 
                                    percentile=percentile, year=year, status=status)
        ued_obj.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/user_edu_qualification_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/user_edu_qualification_add.html',context)

def user_edu_qualification_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    ueq_obj = user_edu_qualification.objects.get(id=int(id))
    ueq_obj.delete()

    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    ueq_list = user_edu_qualification.objects.filter(user_id=int(user_id))
    msg='Record Deleted'
    context = {'edu_list': ueq_list, 'msg': msg}
    return render(request, 'myapp/user_edu_qualification_view.html', context)

def user_edu_qualification_view(request):
    user_id = request.session['user_id']
    ud = user_details.objects.get(user_id=int(user_id))
    ueq_list = user_edu_qualification.objects.filter(user_id=int(user_id))
    msg=''
    context = {'edu_list': ueq_list, 'msg': msg}
    return render(request, 'myapp/user_edu_qualification_view.html', context)



def user_panchayat_applications_certificate_view(request):
    # user_id = int(request.session['user_id'])
    p_a_id = int(request.GET.get('p_a_id'))
    pac_list = panchayat_applications_certificate.objects.filter(p_a_id=p_a_id)
    context = {'data_list': pac_list, 'msg': '', 'p_a_id':p_a_id}
    return render(request, 'myapp/user_panchayat_applications_certificate_view.html', context)


# def  staff_case_details_delete(request):
#     id = request.GET.get('id')
#     print("id="+id)

#     cd_obj = case_details.objects.get(id=int(id))
#     cd_obj.delete()
    
#     user_id = int(request.session['user_id'])
#     case_id = int(request.GET.get('case_id'))
#     cd_list = case_staff_details.objects.filter(case_id=case_id,staff_id=user_id)
#     context = {'data_list': cd_list, 'msg': 'Record Deleted', 'case_id':case_id}
#     return render(request, 'myapp/staff_case_details_view.html', context)


##################################################################################
##########Panchayat#############
def panchayat_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')
        #print(un,pwd)
        #query to select a record based on a condition
        ul = user_login.objects.filter(uname=un, passwd=pwd, u_type='panchayat')

        if len(ul) == 1:
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return render(request,'./myapp/panchayat_home.html')
        else:
            msg = '<h1> Invalid Uname or Password !!!</h1>'
            context ={ 'msg1':msg }
            return render(request, './myapp/panchayat_login.html',context)
    else:
        msg = ''
        context ={ 'msg1':msg }
        return render(request, './myapp/panchayat_login.html',context)


def panchayat_home(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return panchayat_login(request)
    else:
        return render(request,'./myapp/panchayat_home.html')


def panchayat_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return panchayat_login(request)
    else:
        return panchayat_login(request)

def panchayat_changepassword(request):
    if request.method == 'POST':
        opasswd = request.POST.get('opasswd')
        npasswd = request.POST.get('npasswd')
        cpasswd = request.POST.get('cpasswd')
        uname = request.session['user_name']
        try:
            ul = user_login.objects.get(uname=uname,passwd=opasswd,u_type='panchayat')
            if ul is not None:
                ul.passwd=npasswd
                ul.save()
                context = {'msg': 'Password Changed'}
                return render(request, './myapp/panchayat_changepassword.html', context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/panchayat_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Err Not Changed'}
            return render(request, './myapp/panchayat_changepassword.html', context)
    else:
        context = {'msg': ''}
        return render(request, './myapp/panchayat_changepassword.html', context)

def panchayat_panchayat_settings_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        s_id = request.POST.get('s_id')
        block_id = int(request.POST.get('block_id'))
        panchayat_name = request.POST.get('panchayat_name')
        panchayat_code = request.POST.get('panchayat_code')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        pre_name = request.POST.get('pre_name')
        pre_contact = request.POST.get('pre_contact')
        pre_email = request.POST.get('pre_email')
        sec_name = request.POST.get('sec_name')
        sec_contact = request.POST.get('sec_contact')
        sec_email = request.POST.get('sec_email')
        ward_count = request.POST.get('ward_count')

        pd = panchayat_settings.objects.get(id=int(s_id))

        pd.panchayat_name = panchayat_name
        pd.panchayat_code = panchayat_code
        pd.addr = addr
        pd.pin = pin
        pd.pre_name = pre_name
        pd.pre_contact = pre_contact
        pd.pre_email = pre_email
        pd.sec_name = sec_name
        pd.sec_contact = sec_contact
        pd.sec_email = sec_email
        pd.ward_count = ward_count

        pd.save()
        msg = 'Record Updated'
        context = {'pd':pd,'s_id':pd.id,'block_id': block_id,'msg':msg}
        return render(request, './myapp/panchayat_panchayat_settings_edit.html', context)
    else:
        user_id = int(request.session['user_id'])
        pd = panchayat_settings.objects.get(user_id=int(user_id))
        block_id = pd.block_id
        context = {'pd':pd,'s_id':pd.id,'block_id': block_id}
        return render(request, './myapp/panchayat_panchayat_settings_edit.html',context)

from .models import ward_member_details

def panchayat_ward_member_add(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        pd = panchayat_settings.objects.get(user_id = int(request.session['user_id']))
        panchayat_id = pd.id
        member_name = request.POST.get('member_name')
        ward_no = request.POST.get('ward_no')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        uname = email
        password ='1234'
        ul = user_login(uname=uname, passwd=password, u_type='member')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        wd = ward_member_details(user_id=user_id,panchayat_id=panchayat_id,ward_no=ward_no,member_name=member_name,addr=addr,
                                 pin=pin,contact=contact,email=email,status='ok')
        wd.save()
        #pd = panchayat_settings.objects.get(user_id=panchayat_id)
        ward_count = pd.ward_count
        ward_list = []
        for i in range(int(ward_count)):
            ward_list.append(str(i+1))
        context = {'ward_list':ward_list,'msg': 'Record Added'}
        return render(request, './myapp/panchayat_ward_member_add.html', context)
    else:
        pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = pd.id
        ward_count = pd.ward_count
        ward_list = []
        for i in range(int(ward_count)):
            ward_list.append(str(i+1))
        context = {'ward_list': ward_list, 'msg': ''}
        return render(request, './myapp/panchayat_ward_member_add.html', context)



def panchayat_ward_member_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = pd.id
        member_name = request.POST.get('member_name')
        ward_no = request.POST.get('ward_no')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        contact = request.POST.get('contact')
        email = request.POST.get('email')

        md = ward_member_details.objects.get(id=int(s_id))

        md.panchayat_id = panchayat_id
        md.member_name = member_name
        md.ward_no = ward_no
        md.addr = addr
        md.pin = pin
        md.contact = contact
        md.email = email

        md.save()
        msg = 'Record Updated'
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
        context = {'member_list': md_l, 'msg': msg}
        return render(request, './myapp/admin_ward_member_view.html', context)
    else:
        id = request.GET.get('id')
        pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = pd.id
        md = ward_member_details.objects.get(id=int(id))
        pd = panchayat_settings.objects.get(user_id=panchayat_id)
        ward_count = pd.ward_count
        ward_list = []
        for i in range(int(ward_count)):
            ward_list.append(str(i + 1))

        context = {'md':md,'s_id':md.id,'panchayat_id': panchayat_id,'ward_list':ward_list}
        return render(request, './myapp/panchayat_ward_member_edit.html',context)

def panchayat_ward_member_delete(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    id = request.GET.get('id')
    print('id = '+id)


    md = ward_member_details.objects.get(id=int(id))
    user_login.objects.filter(id=md.user_id).delete()
    md.delete()
    pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
    panchayat_id = pd.id
    msg = 'Record Deleted'
    md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
    context = {'member_list': md_l,'msg':msg}
    return render(request, './myapp/panchayat_ward_member_view.html',context)

def panchayat_ward_member_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
    panchayat_id = pd.id
    msg = ''
    md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
    context = {'member_list': md_l, 'msg': msg}
    return render(request, './myapp/panchayat_ward_member_view.html', context)

def panchayat_ward_member_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)

    if request.method == 'POST':
        query = request.POST.get('query')
        pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = pd.id
        msg = ''
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id,member_name__contains=query)
        context = {'member_list': md_l, 'msg': msg}
        return render(request, './myapp/panchayat_ward_member_result.html', context)
    else:
        return render(request, './myapp/panchayat_ward_member_search.html')

from .models import panchayat_news
from datetime import datetime
from django.core.files.storage import FileSystemStorage

def panchayat_news_add(request):
    if request.method == 'POST':
        u_file = request.FILES['document']
        fs = FileSystemStorage()
        file_name = fs.save(u_file.name, u_file)

        descrp = request.POST.get('descrp')
        title = request.POST.get('title')
        user_id = request.session['user_id']
        pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = pd.id

        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        pm = panchayat_news(panchayat_id=panchayat_id,user_id=user_id,title=title,file_name=file_name,
                            descrp=descrp,dt=dt,tm=tm,status='new')
        pm.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/panchayat_news_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/panchayat_news_add.html',context)

def panchayat_news_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    pm = panchayat_news.objects.get(id=int(id))
    pm.delete()

    user_id = request.session['user_id']

    pm_l = panchayat_news.objects.filter(user_id=int(user_id))


    context ={'news_list': pm_l,'msg':'Record deleted'}
    return render(request,'myapp/panchayat_news_view.html',context)

def panchayat_news_view(request):
    user_id = request.session['user_id']

    pm_l = panchayat_news.objects.filter(user_id=int(user_id))
    msg =''
    if len(pm_l) == 0:
        msg = 'no news'
    context = {'news_list': pm_l, 'msg': msg}
    return render(request, 'myapp/panchayat_news_view.html', context)


def panchayat_user_messages_view(request):
    user_id = request.session['user_id']
    pd = panchayat_settings.objects.get(user_id = int(user_id))
    ud_l = user_details.objects.all()
    pm_l = panchayat_user_messages.objects.filter(panchayat_id=pd.id)
    msg =''
    if len(pm_l) ==0:
        msg = 'No Messages'
    context = {'message_list': pm_l,'user_list':ud_l, 'msg': msg}
    return render(request, 'myapp/panchayat_user_messages_view.html', context)

def panchayat_user_messages_reply(request):
    if request.method == 'POST':

        user_id = request.session['user_id']
        message_id = int(request.POST.get('message_id'))
        msg = request.POST.get('answer')
        pd = panchayat_settings.objects.get(user_id=int(user_id))

        um = panchayat_user_messages.objects.filter(
            id=int(message_id),
            panchayat_id=pd.id
        ).first()
        if um is None:
            ud_l = user_details.objects.all()
            pm_l = panchayat_user_messages.objects.filter(panchayat_id=pd.id)
            context = {'message_list': pm_l, 'user_list': ud_l, 'msg': 'Message not found'}
            return render(request, 'myapp/panchayat_user_messages_view.html', context)
        um.remarks = msg
        um.rdt = datetime.today().strftime('%Y-%m-%d')
        um.rtm = datetime.today().strftime('%H:%M:%S')
        um.save()

        ud_l = user_details.objects.all()
        pm_l = panchayat_user_messages.objects.filter(panchayat_id=pd.id)
        msg = ''
        if len(pm_l) == 0:
            msg = 'No Messages'
        context = {'message_list': pm_l, 'user_list': ud_l, 'msg': msg}
        return render(request, 'myapp/panchayat_user_messages_view.html', context)

    else:
        user_id = request.session['user_id']
        message_id = int(request.GET.get('id'))
        pd = panchayat_settings.objects.get(user_id=int(user_id))
        exists = panchayat_user_messages.objects.filter(id=message_id, panchayat_id=pd.id).exists()
        if not exists:
            ud_l = user_details.objects.all()
            pm_l = panchayat_user_messages.objects.filter(panchayat_id=pd.id)
            context = {'message_list': pm_l, 'user_list': ud_l, 'msg': 'Message not found'}
            return render(request, 'myapp/panchayat_user_messages_view.html', context)

        context = { 'message_id': message_id}
        return render(request, './myapp/panchayat_user_messages_reply.html', context)

def panchayat_forms_view(request):
    pf_list = panchayat_forms.objects.all()
    context = {'form_list': pf_list, 'msg': ''}
    return render(request, 'myapp/panchayat_forms_view.html', context)

def panchayat_pending_applications_view(request):
    user_id = int(request.session['user_id'])
    ud_list = user_details.objects.all()
    pd = panchayat_settings.objects.get(user_id = int(user_id))
    panchayat_id=pd.id
    pa_list = panchayat_applications.objects.filter(panchayat_id=panchayat_id,status='pending')
    pf_list = panchayat_forms.objects.all()
    context = {'application_list': pa_list, 'msg': '','form_list': pf_list, 'ud_list':ud_list}
    return render(request, 'myapp/panchayat_pending_applications_view.html', context)

def panchayat_reject_applications_view(request):
    user_id = int(request.session['user_id'])
    ud_list = user_details.objects.all()
    pd = panchayat_settings.objects.get(user_id = int(user_id))
    panchayat_id=pd.id
    pa_list = panchayat_applications.objects.filter(panchayat_id=panchayat_id,status='reject')
    pf_list = panchayat_forms.objects.all()
    context = {'application_list': pa_list, 'msg': '','form_list': pf_list, 'ud_list':ud_list}
    return render(request, 'myapp/panchayat_reject_applications_view.html', context)

def panchayat_open_applications_view(request):
    user_id = int(request.session['user_id'])
    ud_list = user_details.objects.all()
    pd = panchayat_settings.objects.get(user_id = int(user_id))
    panchayat_id=pd.id
    pa_list = panchayat_applications.objects.filter(panchayat_id=panchayat_id,status='open')
    pf_list = panchayat_forms.objects.all()
    context = {'application_list': pa_list, 'msg': '','form_list': pf_list, 'ud_list':ud_list}
    return render(request, 'myapp/panchayat_open_applications_view.html', context)

def panchayat_close_applications_view(request):
    user_id = int(request.session['user_id'])
    ud_list = user_details.objects.all()
    pd = panchayat_settings.objects.get(user_id = int(user_id))
    panchayat_id=pd.id
    pa_list = panchayat_applications.objects.filter(panchayat_id=panchayat_id,status='close')
    pf_list = panchayat_forms.objects.all()
    context = {'application_list': pa_list, 'msg': '','form_list': pf_list, 'ud_list':ud_list}
    return render(request, 'myapp/panchayat_close_applications_view.html', context)


def panchayat_applications_reject(request):
    id = request.GET.get('id')
    print("id="+id)

    pa_obj = panchayat_applications.objects.get(id=int(id))
    pa_obj.status='reject'
    pa_obj.save()



    context ={'msg':'Application Rejected'}
    return render(request,'myapp/panchayat_home.html',context)

def panchayat_applications_open(request):
    id = request.GET.get('id')
    print("id="+id)

    pa_obj = panchayat_applications.objects.get(id=int(id))
    pa_obj.status='open'
    pa_obj.save()



    context ={'msg':'Application Open'}
    return render(request,'myapp/panchayat_home.html',context)

def panchayat_applications_close(request):
    id = request.GET.get('id')
    print("id="+id)

    pa_obj = panchayat_applications.objects.get(id=int(id))
    pa_obj.status='close'
    pa_obj.save()



    context ={'msg':'Application Closed'}
    return render(request,'myapp/panchayat_home.html',context)

# 20. panchayat_applications_certificate - id, p_a_id, user_id,file_path,dt,tm, status 

from .models import panchayat_applications_certificate
from django.core.files.storage import FileSystemStorage
from project.settings import BASE_DIR
from datetime import datetime
import os
def panchayat_applications_certificate_add(request):
    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        
        uploaded_file = request.FILES['document']
        fs = FileSystemStorage()
        file_path = fs.save(uploaded_file.name, uploaded_file)
        p_a_id = int(request.POST.get('p_a_id'))
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        status='ok'
        pac_obj = panchayat_applications_certificate(p_a_id=p_a_id,user_id=user_id, file_path=file_path, dt=dt, tm=tm, status=status)
        pac_obj.save()
        # pa_obj = panchayat_applications.objects.get(id=int(p_a_id))
        # pa_obj.status='close'
        # pa_obj.save()
        context = {'msg': 'Certificate Added '}
        return render(request, 'myapp/panchayat_home.html',context)
    else:
        p_a_id = int(request.GET.get('p_a_id'))
        context = {'msg': '', 'p_a_id':p_a_id}
        return render(request, 'myapp/panchayat_applications_certificate_add.html',context)

def panchayat_applications_certificate_view(request):
    user_id = int(request.session['user_id'])
    p_a_id = int(request.GET.get('p_a_id'))
    pac_list = panchayat_applications_certificate.objects.filter(p_a_id=p_a_id,user_id=user_id)
    context = {'data_list': pac_list, 'msg': '', 'p_a_id':p_a_id}
    return render(request, 'myapp/panchayat_applications_certificate_view.html', context)

def  panchayat_applications_certificate_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    pac_obj = panchayat_applications_certificate.objects.get(id=int(id))
    pac_obj.delete()
    
    user_id = int(request.session['user_id'])
    p_a_id = int(request.GET.get('p_a_id'))
    pac_list = panchayat_applications_certificate.objects.filter(p_a_id=p_a_id,user_id=user_id)
    context = {'data_list': pac_list, 'msg': 'Record deleted', 'p_a_id':p_a_id}
    return render(request, 'myapp/panchayat_applications_certificate_view.html', context)


##########################################################################################
############## WARD MEMBER ###############
def ward_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')
        #print(un,pwd)
        #query to select a record based on a condition
        ul = user_login.objects.filter(uname=un, passwd=pwd, u_type='member')

        if len(ul) == 1:
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return render(request,'./myapp/ward_home.html')
        else:
            msg = '<h1> Invalid Uname or Password !!!</h1>'
            context ={ 'msg1':msg }
            return render(request, './myapp/ward_login.html',context)
    else:
        msg = ''
        context ={ 'msg1':msg }
        return render(request, './myapp/ward_login.html',context)


def ward_home(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return ward_login(request)
    else:
        return render(request,'./myapp/ward_home.html')


def ward_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return ward_login(request)
    else:
        return ward_login(request)

def ward_changepassword(request):
    if request.method == 'POST':
        opasswd = request.POST.get('opasswd')
        npasswd = request.POST.get('npasswd')
        cpasswd = request.POST.get('cpasswd')
        uname = request.session['user_name']
        try:
            ul = user_login.objects.get(uname=uname,passwd=opasswd,u_type='member')
            if ul is not None:
                ul.passwd=npasswd
                ul.save()
                context = {'msg': 'Password Changed'}
                return render(request, './myapp/ward_changepassword.html', context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/ward_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Err Not Changed'}
            return render(request, './myapp/ward_changepassword.html', context)
    else:
        context = {'msg': ''}
        return render(request, './myapp/ward_changepassword.html', context)

def ward_member_details_edit(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return ward_login(request)

    if request.method == 'POST':
        user_id = int(request.session['user_id'])
        s_id = request.POST.get('s_id')
        member_name = request.POST.get('member_name')
        ward_no = request.POST.get('ward_no')
        addr = request.POST.get('addr')
        pin = request.POST.get('pin')
        contact = request.POST.get('contact')
        email = request.POST.get('email')

        md = ward_member_details.objects.get(id=int(s_id))

        md.member_name = member_name
        md.ward_no = ward_no
        md.addr = addr
        md.pin = pin
        md.contact = contact
        md.email = email

        md.save()
        msg = 'Record Updated'
        context = {'md':md,'s_id':md.id,'panchayat_id': md.panchayat_id,'msg':msg}
        return render(request, './myapp/ward_member_details_edit.html', context)
    else:
        user_id = int(request.session['user_id'])
        md = ward_member_details.objects.get(user_id=int(user_id))
        panchayat_id = md.panchayat_id
        context = {'md':md,'s_id':md.id,'panchayat_id': panchayat_id}
        return render(request, './myapp/ward_member_details_edit.html',context)

def ward_panchayat_news_view(request):
    user_id = request.session['user_id']
    wd = ward_member_details.objects.get(user_id=user_id)
    pm_l = panchayat_news.objects.filter(panchayat_id=wd.panchayat_id)
    msg =''
    if len(pm_l) == 0:
        msg = 'no news'
    context = {'news_list': pm_l, 'msg': msg}
    return render(request, 'myapp/ward_panchayat_news_view.html', context)


from .models import ward_news
def ward_news_add(request):
    if request.method == 'POST':
        u_file = request.FILES['document']
        fs = FileSystemStorage()
        file_name = fs.save(u_file.name, u_file)

        descrp = request.POST.get('descrp')
        title = request.POST.get('title')
        user_id = request.session['user_id']
        md = ward_member_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = md.panchayat_id
        ward_no =md.ward_no

        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        pm = ward_news(panchayat_id=panchayat_id,user_id=user_id,title=title,file_name=file_name,
                            descrp=descrp,dt=dt,tm=tm,status='new',ward_no=ward_no)
        pm.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/ward_news_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/ward_news_add.html',context)

def ward_news_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    wn = ward_news.objects.get(id=int(id))
    wn.delete()

    user_id = request.session['user_id']

    wn_l = ward_news.objects.filter(user_id=int(user_id))


    context ={'news_list': wn_l,'msg':'Record deleted'}
    return render(request,'myapp/ward_news_view.html',context)

def ward_news_view(request):
    user_id = request.session['user_id']

    wn_l = ward_news.objects.filter(user_id=int(user_id))
    msg =''
    if len(wn_l) == 0:
        msg = 'no news'
    context = {'news_list': wn_l, 'msg': msg}
    return render(request, 'myapp/ward_news_view.html', context)


from .models import ward_covid
def ward_covid_add(request):
    if request.method == 'POST':

        poscase = request.POST.get('poscase')
        negcase = request.POST.get('negcase')
        user_id = request.session['user_id']
        md = ward_member_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = md.panchayat_id
        ward_no =md.ward_no

        dt = datetime.today().strftime('%Y-%m-%d')
        status='new'


        pm = ward_covid(panchayat_id=panchayat_id,user_id=int(user_id),ward_no=ward_no,poscase=poscase,
                        negcase=negcase,dt=dt,status=status)
        pm.save()

        context = {'msg':'Record added'}
        return render(request, 'myapp/ward_covid_add.html',context)

    else:
        context = {'msg':''}
        return render(request, 'myapp/ward_covid_add.html',context)

def ward_covid_delete(request):
    id = request.GET.get('id')
    print("id="+id)

    wn = ward_covid.objects.get(id=int(id))
    wn.delete()

    user_id = request.session['user_id']

    wn_l = ward_covid.objects.filter(user_id=int(user_id))


    context ={'covid_list': wn_l,'msg':'Record deleted'}
    return render(request,'myapp/ward_covid_view.html',context)

def ward_covid_view(request):
    user_id = request.session['user_id']

    wn_l = ward_covid.objects.filter(user_id=int(user_id))
    msg =''
    if len(wn_l) == 0:
        msg = 'no data'
    context = {'covid_list': wn_l, 'msg': msg}
    return render(request, 'myapp/ward_covid_view.html', context)



def ward_member_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return ward_login(request)

    md = ward_member_details.objects.get(user_id=int(request.session['user_id']))
    panchayat_id = md.panchayat_id

    if request.method == 'POST':
        query = request.POST.get('query', '').strip()
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
        if query:
            md_l = md_l.filter(member_name__icontains=query) | md_l.filter(ward_no__icontains=query)
        msg = '' if md_l.exists() else 'No members found'
        context = {'member_list': md_l.distinct(), 'msg': msg}
        return render(request, './myapp/ward_member_result.html', context)
    else:
        return render(request, './myapp/ward_member_search.html', {'msg': ''})


def ward_user_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return ward_login(request)

    md = ward_member_details.objects.get(user_id=int(request.session['user_id']))
    panchayat_id = md.panchayat_id
    ward_no = md.ward_no

    if request.method == 'POST':
        query = request.POST.get('query', '').strip()
        user_qs = user_details.objects.filter(
            panchayat_id=panchayat_id,
            ward_no=ward_no
        )
        if query:
            user_qs = user_qs.filter(house_no__contains=query)
        msg = '' if user_qs.exists() else 'No users found'
        context = {'user_list': user_qs, 'msg': msg}
        return render(request, './myapp/ward_user_result.html', context)
    else:
        user_qs = user_details.objects.filter(
            panchayat_id=panchayat_id,
            ward_no=ward_no
        )
        msg = '' if user_qs.exists() else 'No users found'
        context = {'user_list': user_qs, 'msg': msg}
        return render(request, './myapp/ward_user_result.html', context)

def ward_user_approval_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)

    wd = ward_member_details.objects.get(user_id=user_id)
    pending_users = user_details.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='new'
    )
    context = {'user_list': pending_users, 'msg': ''}
    return render(request, 'myapp/ward_user_approval_view.html', context)

def ward_user_approve(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)

    id = int(request.GET.get('id'))
    wd = ward_member_details.objects.get(user_id=user_id)
    updated_count = user_details.objects.filter(
        id=id,
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='new'
    ).update(status='ok')

    msg = 'User approved' if updated_count else 'User not found'
    pending_users = user_details.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='new'
    )
    context = {'user_list': pending_users, 'msg': msg}
    return render(request, 'myapp/ward_user_approval_view.html', context)

def ward_user_reject(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)

    id = int(request.GET.get('id'))
    wd = ward_member_details.objects.get(user_id=user_id)
    updated_count = user_details.objects.filter(
        id=id,
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='new'
    ).update(status='reject')

    msg = 'User rejected' if updated_count else 'User not found'
    pending_users = user_details.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='new'
    )
    context = {'user_list': pending_users, 'msg': msg}
    return render(request, 'myapp/ward_user_approval_view.html', context)


def ward_user_messages_view(request):
    user_id = request.session['user_id']
    wd = ward_member_details.objects.get(user_id = int(user_id))
    ud_l = user_details.objects.all()
    pm_l = ward_user_messages.objects.filter(panchayat_id=wd.panchayat_id, ward_no=wd.ward_no)
    msg =''
    if len(pm_l) ==0:
        msg = 'No Messages'
    context = {'message_list': pm_l,'user_list':ud_l, 'msg': msg}
    return render(request, 'myapp/ward_user_messages_view.html', context)

def ward_user_messages_reply(request):
    if request.method == 'POST':

        user_id = request.session['user_id']
        message_id = int(request.POST.get('message_id'))
        msg = request.POST.get('answer')
        wd = ward_member_details.objects.get(user_id=int(user_id))

        um = ward_user_messages.objects.filter(
            id=int(message_id),
            panchayat_id=wd.panchayat_id,
            ward_no=wd.ward_no
        ).first()
        if um is None:
            ud_l = user_details.objects.all()
            pm_l = ward_user_messages.objects.filter(panchayat_id=wd.panchayat_id, ward_no=wd.ward_no)
            context = {'message_list': pm_l, 'user_list': ud_l, 'msg': 'Message not found'}
            return render(request, 'myapp/ward_user_messages_view.html', context)
        um.remarks = msg
        um.rdt = datetime.today().strftime('%Y-%m-%d')
        um.rtm = datetime.today().strftime('%H:%M:%S')
        um.save()

        ud_l = user_details.objects.all()
        pm_l = ward_user_messages.objects.filter(panchayat_id=wd.panchayat_id, ward_no=wd.ward_no)
        msg = ''
        if len(pm_l) == 0:
            msg = 'No Messages'
        context = {'message_list': pm_l, 'user_list': ud_l, 'msg': msg}
        return render(request, 'myapp/ward_user_messages_view.html', context)
    else:
        user_id = request.session['user_id']
        message_id = int(request.GET.get('id'))
        wd = ward_member_details.objects.get(user_id=int(user_id))
        exists = ward_user_messages.objects.filter(
            id=message_id,
            panchayat_id=wd.panchayat_id,
            ward_no=wd.ward_no
        ).exists()
        if not exists:
            ud_l = user_details.objects.all()
            pm_l = ward_user_messages.objects.filter(panchayat_id=wd.panchayat_id, ward_no=wd.ward_no)
            context = {'message_list': pm_l, 'user_list': ud_l, 'msg': 'Message not found'}
            return render(request, 'myapp/ward_user_messages_view.html', context)

        context = { 'message_id': message_id}
        return render(request, './myapp/ward_user_messages_reply.html', context)

def ward_panchayat_settings_view(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    user_id = request.session['user_id']
    ud = ward_member_details.objects.get(user_id=int(user_id))
    pd_l = panchayat_settings.objects.filter(id=ud.panchayat_id)
    context = {'panchayat_list':pd_l,'block_id': user_id}
    return render(request, './myapp/ward_panchayat_settings_view.html',context)
#################################################################################
############# Employer ###############
############## Public User ####################
from .models import user_details

def employer_login_check(request):
    if request.method == 'POST':
        
        user_input = request.POST.get('captcha', '')
        real_captcha = request.session.get('captcha_text', '')
        # if user_input.upper() != real_captcha:
        #     context = {'msg': 'Invalid Captcha'}
        #     return render(request, 'myapp/user_login.html',context)
            
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='employer')
        print(len(ul))
        if len(ul) == 1:
            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/employer_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials'}
            return render(request, 'myapp/employer_login.html',context)
    else:
        return render(request, 'myapp/employer_login.html')

def employer_home(request):

    context = {'uname':request.session['user_name']}
    return render(request,'./myapp/employer_home.html',context)
    #send_mail("heoo", "hai", '@gmail.com')

# 14. employer_details - id, user_id, fname, lname, company_name, descp, email, contact, status
from .models import employer_details
def employer_details_add(request):
    if request.method == 'POST':

        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        company_name = request.POST.get('company_name')
        descp = request.POST.get('descp')
        # addr = request.POST.get('addr')
        # pin = request.POST.get('pin')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        status = 'ok'
        
        
        password = request.POST.get('pwd')
        uname=email
        #status = "new"

        ul = user_login(uname=uname, passwd=password, u_type='employer')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        ed_obj = employer_details(user_id=user_id,fname=fname, lname=lname, company_name=company_name, descp=descp,
                              contact=contact, email=email,status=status )
        ed_obj.save()

        print(user_id)
        context = {'msg': 'Employer Registered'}
        return render(request, 'myapp/employer_login.html',context)

    else:
        return render(request, 'myapp/employer_details_add.html')

def employer_details_edit(request):
    if request.method == 'POST':

        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        company_name = request.POST.get('company_name')
        descp = request.POST.get('descp')
        email = request.POST.get('email')
        contact = request.POST.get('contact')



        user_id = int(request.session['user_id'])

        ed_obj = employer_details.objects.get(user_id=user_id)
        ed_obj.fname = fname
        ed_obj.lname = lname
        ed_obj.company_name = company_name
        ed_obj.descp = descp
        ed_obj.contact = contact
        ed_obj.email = email
        ed_obj.save()

        print(user_id)
        context = {'msg': 'Employer Details Updated','ed':ed_obj}
        return render(request, 'myapp/employer_details_edit.html',context)

    else:
        user_id = int(request.session['user_id'])

        ed_obj = employer_details.objects.get(user_id=user_id)

        context = {'ed': ed_obj, 'msg': ''}
        return render(request, 'myapp/employer_details_edit.html',context)


def employer_changepassword(request):
    if request.method == 'POST':
        
        uname = request.session['user_name']
        new_password = request.POST.get('new_password')
        current_password = request.POST.get('current_password')
        print("username:::" + uname)
        print("current_password" + str(current_password))

        try:

            ul = user_login.objects.get(uname=uname, passwd=current_password)

            if ul is not None:
                ul.passwd = new_password  # change field
                ul.save()
                context = {'msg':'Password Changed Successfully'}
                return render(request, './myapp/employer_changepassword.html',context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/employer_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Not Changed'}
            return render(request, './myapp/employer_changepassword.html', context)
    else:
        return render(request, './myapp/employer_changepassword.html')



def employer_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return employer_login_check(request)
    else:
        return employer_login_check(request)


# 16. search_log - id, user_id, search_query, dt, tm, status
from .models import search_log
def employer_user_search(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return employer_login_check(request)

    if request.method == 'POST':
        search_query = request.POST.get('query')
        search_query2 = search_query
        ##################################
        search_query2 = search_query2.replace(',',' ')
        keywords_list = search_query2.split(' ')
        user_list = []
        for keyword in keywords_list:
            ueq_list = user_edu_qualification.objects.filter(course__contains=keyword)
            for ueq_obj in ueq_list:
                ud_obj = user_details.objects.get(user_id=ueq_obj.user_id)
                user_list.append(ud_obj)
        ######################################
        user_id = int(request.session['user_id'])
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        sl_obj = search_log(user_id=user_id,search_query=search_query,dt=dt,tm=tm,status='ok')
        sl_obj.save()
        context = {'user_list': user_list, 'msg': ''}
        return render(request, './myapp/employer_search_result.html', context)
    else:
        return render(request, './myapp/employer_user_search.html')

def employer_user_edu_qualification_view(request):
    user_id = request.GET.get('user_id')
    ud = user_details.objects.get(user_id=int(user_id))
    ueq_list = user_edu_qualification.objects.filter(user_id=int(user_id))
    msg=''
    context = {'edu_list': ueq_list, 'msg': msg}
    return render(request, 'myapp/employer_user_edu_qualification_view.html', context)

# 16. search_log - id, user_id, search_query, dt, tm, status
def employer_search_log_view(request):
    user_id = request.session['user_id']
    search_list = search_log.objects.filter(user_id=int(user_id))
    context = {'search_list': search_list}
    return render(request, 'myapp/employer_search_log_view.html', context)

def employer_user_search_2(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return employer_login_check(request)

    if request.method == 'GET':
        search_query = request.GET.get('query')
        search_query2 = search_query
        ##################################
        search_query2 = search_query2.replace(',',' ')
        keywords_list = search_query2.split(' ')
        user_list = []
        for keyword in keywords_list:
            ueq_list = user_edu_qualification.objects.filter(course__contains=keyword)
            for ueq_obj in ueq_list:
                ud_obj = user_details.objects.get(user_id=ueq_obj.user_id)
                user_list.append(ud_obj)
        ######################################
        context = {'user_list': user_list, 'msg': ''}
        return render(request, './myapp/employer_search_result.html', context)
    else:
        return render(request, './myapp/employer_user_search.html')

######################################################################################
################################
# views.py
import random, string, io
from django.http import HttpResponse
from django.shortcuts import render
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# Helper: generate captcha text
def random_text(length=5):
    chars = [c for c in (string.ascii_uppercase + string.digits) if c not in "0O1Il"]
    return "".join(random.choice(chars) for _ in range(length))

# Helper: create the captcha image
def create_captcha_image(text, width=200, height=70):
    # background color
    bg = (255, 255, 255)
    fg = (20, 20, 20)

    # create blank image
    image = Image.new('RGB', (width, height), bg)
    font = ImageFont.truetype("arial.ttf", 40)  # change to path to a valid TTF on your system
    draw = ImageDraw.Draw(image)

    # draw random lines for noise
    for _ in range(5):
        start = (random.randint(0, width), random.randint(0, height))
        end = (random.randint(0, width), random.randint(0, height))
        draw.line([start, end], fill=(100, 100, 100), width=2)

    # draw captcha text
    text_width, text_height = draw.textsize(text, font=font)
    x = (width - text_width) / 2
    y = (height - text_height) / 2
    draw.text((x, y), text, font=font, fill=fg)

    # apply some filters
    image = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
    image = image.filter(ImageFilter.GaussianBlur(0.5))

    return image

# View to serve captcha image
def captcha_image(request):
    text = random_text()
    request.session['captcha_text'] = text  # store in session for validation later
    image = create_captcha_image(text)

    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    return HttpResponse(buffer.getvalue(), content_type='image/png')
