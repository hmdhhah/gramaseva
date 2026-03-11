from django.shortcuts import render, redirect
import json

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

def ward_list_view(request):
    panchayat_id = str(request.GET.get('panchayat_id', '')).strip()
    if not panchayat_id.isdigit():
        return render(request, './myapp/ward_list_view.html', {'panchayat_id': '', 'ward_list': []})
    panchayat_id = int(panchayat_id)
    panchayat_obj = panchayat_settings.objects.filter(id=panchayat_id).first()
    ward_list = []
    if panchayat_obj and str(panchayat_obj.ward_count).isdigit():
        ward_list = [str(i + 1) for i in range(int(panchayat_obj.ward_count))]
    context = {'panchayat_id': panchayat_id, 'ward_list': ward_list}
    return render(request, './myapp/ward_list_view.html', context)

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
        state_id = int(request.POST.get('state_id', 0))
        district_id = int(request.POST.get('district_id', 0))
        block_id = int(request.POST.get('block_id', 0))
        if state_id <= 0 or district_id <= 0 or block_id <= 0:
            sd = state_settings.objects.all()
            context = {'state_list': sd, 'msg': 'Please select state, district and block.'}
            return render(request, './myapp/admin_panchayat_settings_search.html', context)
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
from .models import employer_details, job_postings, job_applications, user_resumes, job_bookmarks
from .models import user_complaints, panchayat_events
from .models import ward_boundaries, public_facilities

def user_login_check(request):
    if request.method == 'POST':
        user_input = str(request.POST.get('captcha', '')).strip().upper()
        real_captcha = str(request.session.get('captcha_text', '')).strip().upper()
        request.session.pop('captcha_text', None)
        if not user_input or user_input != real_captcha:
            context = {'msg': 'Invalid CAPTCHA', 'random': random.random()}
            return render(request, 'myapp/user_login.html', context)
            
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='user')
        print(len(ul))
        if len(ul) == 1:
            user_obj = ul[0]
            ud = user_details.objects.filter(user_id=user_obj.id).first()
            if ud is None:
                context = {'msg': 'Profile not found. Please contact Panchayat office.', 'random': random.random()}
                return render(request, 'myapp/user_login.html', context)
            if str(ud.status).lower() != 'ok':
                context = {'msg': 'Your account is pending Ward Member approval.', 'random': random.random()}
                return render(request, 'myapp/user_login.html', context)

            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/user_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials', 'random': random.random()}
            return render(request, 'myapp/user_login.html',context)
    else:
        return render(request, 'myapp/user_login.html', {'random': random.random()})


def user_home(request):
    uname = request.session.get('user_name', '')
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)

    ud = user_details.objects.filter(user_id=user_id).first()
    if ud is None:
        return user_login_check(request)

    panchayat_news_list = []
    ward_news_list = []
    upcoming_events = []
    notifications = []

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

    # Stable analytics calculations
    panchayat_news_list = panchayat_news.objects.filter(
        panchayat_id=ud.panchayat_id
    ).order_by('-id')[:5]
    ward_news_list = ward_news.objects.filter(
        panchayat_id=ud.panchayat_id,
        ward_no=ud.ward_no
    ).order_by('-id')[:5]
    upcoming_events = panchayat_events.objects.filter(
        panchayat_id=ud.panchayat_id,
        status='active'
    ).order_by('event_date', 'event_time')[:6]

    analytics["ward_member_count"] = ward_member_details.objects.filter(
        panchayat_id=ud.panchayat_id,
        ward_no=ud.ward_no
    ).count()

    app_qs = panchayat_applications.objects.filter(user_id=user_id)
    analytics["applications_total"] = app_qs.count()
    analytics["applications_pending"] = app_qs.filter(status__iexact='pending').count()
    analytics["applications_open"] = app_qs.filter(status__iexact='open').count()
    analytics["applications_close"] = app_qs.filter(status__in=['close', 'closed', 'Close', 'Closed']).count()
    analytics["applications_reject"] = app_qs.filter(status__in=['reject', 'rejected', 'Reject', 'Rejected']).count()

    analytics["panchayat_messages_count"] = panchayat_user_messages.objects.filter(
        panchayat_id=ud.panchayat_id,
        user_id=user_id
    ).count()
    analytics["ward_messages_count"] = ward_user_messages.objects.filter(
        panchayat_id=ud.panchayat_id,
        ward_no=ud.ward_no,
        user_id=user_id
    ).count()

    analytics["news_total"] = (
        panchayat_news.objects.filter(panchayat_id=ud.panchayat_id).count()
        + ward_news.objects.filter(panchayat_id=ud.panchayat_id, ward_no=ud.ward_no).count()
    )

    # Notifications are non-critical; never break analytics if this part fails
    try:
        user_job_ids = list(
            job_applications.objects.filter(user_id=user_id).values_list('job_id', flat=True)
        )
        job_map = {j.id: j for j in job_postings.objects.filter(id__in=user_job_ids)}
        employer_map = {
            e.user_id: e
            for e in employer_details.objects.filter(
                user_id__in=[j.emp_id for j in job_map.values()]
            )
        }
        for ja in job_applications.objects.filter(user_id=user_id).order_by('-id')[:8]:
            if str(ja.status).lower() == 'applied':
                continue
            job_obj = job_map.get(ja.job_id)
            emp_obj = employer_map.get(job_obj.emp_id) if job_obj else None
            notifications.append({
                'title': 'Job application ' + str(ja.status).title(),
                'detail': str(job_obj.job_role if job_obj else 'Job') + ' at ' + str(emp_obj.company_name if emp_obj else 'Employer'),
                'dt': (ja.last_update_dt if ja.last_update_dt else ja.dt),
                'tm': (ja.last_update_tm if ja.last_update_tm else ja.tm),
                'link': 'user_job_applications_history',
                'kind': 'job',
            })

        panchayat_reply_qs = panchayat_user_messages.objects.filter(
            panchayat_id=ud.panchayat_id,
            user_id=user_id
        ).exclude(remarks='').order_by('-id')[:6]
        for pm in panchayat_reply_qs:
            notifications.append({
                'title': 'Reply from Panchayat',
                'detail': pm.title,
                'dt': (pm.rdt if pm.rdt else pm.dt),
                'tm': (pm.rtm if pm.rtm else pm.tm),
                'link': 'user_panchayat_messages_view',
                'kind': 'message',
            })

        ward_reply_qs = ward_user_messages.objects.filter(
            panchayat_id=ud.panchayat_id,
            ward_no=ud.ward_no,
            user_id=user_id
        ).exclude(remarks='').order_by('-id')[:6]
        for wm in ward_reply_qs:
            notifications.append({
                'title': 'Reply from Ward Member',
                'detail': wm.title,
                'dt': (wm.rdt if wm.rdt else wm.dt),
                'tm': (wm.rtm if wm.rtm else wm.tm),
                'link': 'user_ward_messages_view',
                'kind': 'message',
            })

        pa_qs = panchayat_applications.objects.filter(user_id=user_id).exclude(status__iexact='pending').order_by('-id')[:6]
        for pa in pa_qs:
            notifications.append({
                'title': 'Form application ' + str(pa.status).title(),
                'detail': 'Your panchayat application status was updated',
                'dt': pa.dt,
                'tm': pa.tm,
                'link': 'user_panchayat_applications_view',
                'kind': 'application',
            })

        complaint_qs = user_complaints.objects.filter(user_id=user_id).exclude(status='Pending').order_by('-id')[:6]
        for cp in complaint_qs:
            notifications.append({
                'title': 'Complaint ' + str(cp.status).title(),
                'detail': cp.title,
                'dt': (cp.udt if cp.udt else cp.dt),
                'tm': (cp.utm if cp.utm else cp.tm),
                'link': 'user_complaint_view',
                'kind': 'complaint',
            })

        notifications = sorted(
            notifications,
            key=lambda n: str(n.get('dt', '')) + ' ' + str(n.get('tm', '')),
            reverse=True
        )[:10]
    except Exception:
        notifications = []

    context = {
        "uname": uname,
        "panchayat_news_list": panchayat_news_list,
        "ward_news_list": ward_news_list,
        "upcoming_events": upcoming_events,
        "notifications": notifications,
        "analytics": analytics,
    }
    return render(request, "./myapp/user_home.html", context)

def _build_user_job_listing_data(user_id, params):
    q = str(params.get('q', '')).strip().lower()
    skill = str(params.get('skill', '')).strip().lower()
    company = str(params.get('company', '')).strip().lower()
    only_saved = str(params.get('only_saved', '')).strip() == '1'

    job_list = list(job_postings.objects.filter(status='open').order_by('-id'))
    employer_ids = [job.emp_id for job in job_list]
    employer_map = {
        emp.user_id: emp
        for emp in employer_details.objects.filter(user_id__in=employer_ids)
    }
    active_application_map = {}
    active_application_qs = job_applications.objects.filter(user_id=user_id).exclude(status='withdrawn').order_by('-id')
    for app_obj in active_application_qs:
        if app_obj.job_id not in active_application_map:
            active_application_map[app_obj.job_id] = app_obj

    saved_job_ids = set(
        job_bookmarks.objects.filter(user_id=user_id, status='saved').values_list('job_id', flat=True)
    )
    resume_list = list(user_resumes.objects.filter(user_id=user_id, status='active').order_by('-id'))
    job_rows = []
    for job in job_list:
        emp = employer_map.get(job.emp_id)
        company_name = (emp.company_name if emp else '').strip()
        app_obj = active_application_map.get(job.id)

        search_blob = ' '.join([
            str(job.job_role or ''),
            str(job.skillset or ''),
            str(company_name or ''),
            str(job.job_descp or ''),
        ]).lower()
        if q and q not in search_blob:
            continue
        if skill and skill not in str(job.skillset or '').lower():
            continue
        if company and company not in company_name.lower():
            continue
        if only_saved and job.id not in saved_job_ids:
            continue

        job_rows.append({
            'job': job,
            'company_name': (company_name if company_name else 'N/A'),
            'contact_name': ((str(emp.fname) + ' ' + str(emp.lname)).strip() if emp else 'N/A'),
            'email': emp.email if emp else 'N/A',
            'contact': emp.contact if emp else 'N/A',
            'application_status': (app_obj.status if app_obj else ''),
            'bookmarked': (job.id in saved_job_ids),
        })

    filters = {
        'q': str(params.get('q', '')).strip(),
        'skill': str(params.get('skill', '')).strip(),
        'company': str(params.get('company', '')).strip(),
        'only_saved': '1' if only_saved else '',
    }
    return job_rows, resume_list, filters

def user_job_listings_view(request, msg=''):
    try:
        user_id = int(request.session['user_id'])
        request.session['user_name']
    except:
        return user_login_check(request)

    job_rows, resume_list, filters = _build_user_job_listing_data(user_id, request.GET)
    context = {
        'job_rows': job_rows,
        'resume_list': resume_list,
        'filters': filters,
        'msg': msg
    }
    return render(request, './myapp/user_job_listings_view.html', context)

def user_job_apply(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)

    if request.method != 'POST':
        return user_job_listings_view(request)

    try:
        job_id = int(request.POST.get('job_id', 0))
    except:
        job_id = 0
    if job_id <= 0:
        return user_job_listings_view(request, 'Invalid job selection')

    job_obj = job_postings.objects.filter(id=job_id, status='open').first()
    if job_obj is None:
        return user_job_listings_view(request, 'Selected job is not available')

    ud_obj = user_details.objects.filter(user_id=user_id).first()
    if ud_obj is None:
        return user_job_listings_view(request, 'Profile not found. Please update your profile first.')

    existing_application = job_applications.objects.filter(
        job_id=job_id,
        user_id=user_id
    ).exclude(status='withdrawn').order_by('-id').first()
    if existing_application is not None:
        return user_job_listings_view(
            request,
            'You already applied for this job. Current status: ' + str(existing_application.status).title()
        )

    resume_file = request.FILES.get('resume')
    resume_id = str(request.POST.get('resume_id', '')).strip()
    resume_path = ''
    resume_title = ''
    if resume_file:
        fs = FileSystemStorage()
        resume_path = fs.save(resume_file.name, resume_file)
        dt0 = datetime.today().strftime('%Y-%m-%d')
        tm0 = datetime.today().strftime('%H:%M:%S')
        version_title = 'Resume ' + dt0 + ' ' + tm0
        has_default = user_resumes.objects.filter(user_id=user_id, status='active', is_default='yes').exists()
        user_resumes.objects.create(
            user_id=user_id,
            title=version_title,
            file_path=resume_path,
            is_default=('no' if has_default else 'yes'),
            dt=dt0,
            tm=tm0,
            status='active'
        )
        resume_title = version_title
    elif resume_id:
        try:
            resume_obj = user_resumes.objects.get(id=int(resume_id), user_id=user_id, status='active')
        except:
            resume_obj = None
        if resume_obj is None:
            return user_job_listings_view(request, 'Selected resume version not found')
        resume_path = resume_obj.file_path
        resume_title = resume_obj.title
    else:
        resume_obj = user_resumes.objects.filter(user_id=user_id, status='active', is_default='yes').first()
        if resume_obj:
            resume_path = resume_obj.file_path
            resume_title = resume_obj.title
        else:
            return user_job_listings_view(request, 'Upload a new resume or choose an existing resume version')

    cover_letter = str(request.POST.get('cover_letter', '')).strip()

    dt = datetime.today().strftime('%Y-%m-%d')
    tm = datetime.today().strftime('%H:%M:%S')
    job_applications.objects.create(
        job_id=job_id,
        user_id=user_id,
        resume_path=resume_path,
        resume_title=resume_title,
        cover_letter=cover_letter,
        applicant_name=((str(ud_obj.fname) + ' ' + str(ud_obj.lname)).strip()),
        applicant_email=ud_obj.email,
        applicant_contact=ud_obj.contact,
        eligibility_result='',
        dt=dt,
        tm=tm,
        last_update_dt=dt,
        last_update_tm=tm,
        status='applied'
    )
    return user_job_listings_view(request, 'Job applied successfully')

def user_job_applications_history(request, msg=''):
    try:
        user_id = int(request.session['user_id'])
        request.session['user_name']
    except:
        return user_login_check(request)

    application_list = list(job_applications.objects.filter(user_id=user_id).order_by('-id'))
    job_ids = [a.job_id for a in application_list]
    job_map = {j.id: j for j in job_postings.objects.filter(id__in=job_ids)}

    employer_ids = [j.emp_id for j in job_map.values()]
    employer_map = {
        emp.user_id: emp
        for emp in employer_details.objects.filter(user_id__in=employer_ids)
    }

    history_rows = []
    for app_obj in application_list:
        job_obj = job_map.get(app_obj.job_id)
        emp_obj = employer_map.get(job_obj.emp_id) if job_obj else None
        history_rows.append({
            'application': app_obj,
            'job_role': (job_obj.job_role if job_obj else 'N/A'),
            'company_name': (emp_obj.company_name if emp_obj else 'N/A'),
            'can_withdraw': (app_obj.status in ['applied', 'shortlisted']),
        })

    context = {
        'history_rows': history_rows,
        'msg': msg,
    }
    return render(request, './myapp/user_job_applications_history.html', context)

def user_saved_jobs_view(request):
    try:
        user_id = int(request.session['user_id'])
        request.session['user_name']
    except:
        return user_login_check(request)
    params = {
        'q': request.GET.get('q', ''),
        'skill': request.GET.get('skill', ''),
        'company': request.GET.get('company', ''),
    }
    params['only_saved'] = '1'
    job_rows, resume_list, filters = _build_user_job_listing_data(user_id, params)
    context = {
        'job_rows': job_rows,
        'resume_list': resume_list,
        'filters': filters,
        'msg': '',
        'saved_view': '1',
    }
    return render(request, './myapp/user_job_listings_view.html', context)

def user_job_bookmark_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)
    if request.method != 'POST':
        return user_job_listings_view(request)
    try:
        job_id = int(request.POST.get('job_id', 0))
    except:
        job_id = 0
    if job_id <= 0:
        return user_job_listings_view(request, 'Invalid job selection')
    dt = datetime.today().strftime('%Y-%m-%d')
    tm = datetime.today().strftime('%H:%M:%S')
    obj = job_bookmarks.objects.filter(user_id=user_id, job_id=job_id).first()
    if obj:
        obj.status = 'saved'
        obj.dt = dt
        obj.tm = tm
        obj.save()
    else:
        job_bookmarks.objects.create(user_id=user_id, job_id=job_id, dt=dt, tm=tm, status='saved')
    return user_job_listings_view(request, 'Job saved')

def user_job_bookmark_remove(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)
    if request.method != 'POST':
        return user_job_listings_view(request)
    try:
        job_id = int(request.POST.get('job_id', 0))
    except:
        job_id = 0
    if job_id <= 0:
        return user_job_listings_view(request, 'Invalid job selection')
    job_bookmarks.objects.filter(user_id=user_id, job_id=job_id).delete()
    return user_job_listings_view(request, 'Job removed from saved list')

def user_resume_versions_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)

    msg = ''
    if request.method == 'POST':
        resume_file = request.FILES.get('resume')
        title = str(request.POST.get('title', '')).strip()
        if not resume_file:
            msg = 'Please choose a resume file'
        else:
            fs = FileSystemStorage()
            resume_path = fs.save(resume_file.name, resume_file)
            dt = datetime.today().strftime('%Y-%m-%d')
            tm = datetime.today().strftime('%H:%M:%S')
            if not title:
                title = 'Resume ' + dt + ' ' + tm
            has_default = user_resumes.objects.filter(user_id=user_id, status='active', is_default='yes').exists()
            user_resumes.objects.create(
                user_id=user_id,
                title=title,
                file_path=resume_path,
                is_default=('no' if has_default else 'yes'),
                dt=dt,
                tm=tm,
                status='active'
            )
            msg = 'Resume version added'

    resume_list = user_resumes.objects.filter(user_id=user_id, status='active').order_by('-id')
    context = {'resume_list': resume_list, 'msg': msg}
    return render(request, './myapp/user_resume_versions_view.html', context)

def user_resume_set_default(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)
    if request.method != 'POST':
        return user_resume_versions_view(request)

    try:
        resume_id = int(request.POST.get('resume_id', 0))
    except:
        resume_id = 0
    resume_obj = user_resumes.objects.filter(id=resume_id, user_id=user_id, status='active').first()
    if resume_obj is None:
        return user_resume_versions_view(request)

    user_resumes.objects.filter(user_id=user_id, status='active').update(is_default='no')
    resume_obj.is_default = 'yes'
    resume_obj.save()
    resume_list = user_resumes.objects.filter(user_id=user_id, status='active').order_by('-id')
    context = {'resume_list': resume_list, 'msg': 'Default resume updated'}
    return render(request, './myapp/user_resume_versions_view.html', context)

def user_job_application_withdraw(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)

    if request.method != 'POST':
        return user_job_applications_history(request)

    try:
        application_id = int(request.POST.get('application_id', 0))
    except:
        application_id = 0
    app_obj = job_applications.objects.filter(id=application_id, user_id=user_id).first()
    if app_obj is None:
        return user_job_applications_history(request, 'Application not found')

    if app_obj.status not in ['applied', 'shortlisted']:
        return user_job_applications_history(request, 'This application cannot be withdrawn now')

    dt = datetime.today().strftime('%Y-%m-%d')
    tm = datetime.today().strftime('%H:%M:%S')
    app_obj.status = 'withdrawn'
    app_obj.last_update_dt = dt
    app_obj.last_update_tm = tm
    app_obj.save()
    return user_job_applications_history(request, 'Application withdrawn')

def user_complaint_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)

    msg = ''
    if request.method == 'POST':
        category = str(request.POST.get('category', '')).strip()
        title = str(request.POST.get('title', '')).strip()
        descrp = str(request.POST.get('descrp', '')).strip()
        latitude = str(request.POST.get('latitude', '')).strip()
        longitude = str(request.POST.get('longitude', '')).strip()
        google_map_link = str(request.POST.get('google_map_link', '')).strip()
        if (not google_map_link) and latitude and longitude:
            google_map_link = 'https://maps.google.com/?q=' + latitude + ',' + longitude
        ud = user_details.objects.filter(user_id=user_id).first()
        if ud is None:
            return user_login_check(request)
        if not category or not title or not descrp:
            msg = 'Please fill all complaint fields'
        else:
            dt = datetime.today().strftime('%Y-%m-%d')
            tm = datetime.today().strftime('%H:%M:%S')
            user_complaints.objects.create(
                user_id=user_id,
                panchayat_id=ud.panchayat_id,
                ward_no=ud.ward_no,
                category=category,
                title=title,
                descrp=descrp,
                latitude=latitude,
                longitude=longitude,
                google_map_link=google_map_link,
                dt=dt,
                tm=tm,
                status='Pending',
                remarks='',
                udt=dt,
                utm=tm
            )
            msg = 'Complaint submitted'

    complaint_list = user_complaints.objects.filter(user_id=user_id).order_by('-id')
    context = {'complaint_list': complaint_list, 'msg': msg}
    return render(request, './myapp/user_complaint_add.html', context)

def user_complaint_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)
    complaint_list = user_complaints.objects.filter(user_id=user_id).order_by('-id')
    context = {'complaint_list': complaint_list, 'msg': ''}
    return render(request, './myapp/user_complaint_view.html', context)

def user_event_calendar_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return user_login_check(request)
    ud = user_details.objects.filter(user_id=user_id).first()
    if ud is None:
        return user_login_check(request)
    event_list = panchayat_events.objects.filter(
        panchayat_id=ud.panchayat_id,
        status='active'
    ).order_by('event_date', 'event_time')
    context = {'event_list': event_list, 'msg': ''}
    return render(request, './myapp/user_event_calendar_view.html', context)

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
        ud.latitude = str(request.POST.get('latitude', '')).strip()
        ud.longitude = str(request.POST.get('longitude', '')).strip()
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
        certificate_path = ''
        uploaded_file = request.FILES.get('certificate')
        if uploaded_file:
            fs = FileSystemStorage()
            certificate_path = fs.save(uploaded_file.name, uploaded_file)

        year = request.POST.get('year')
        status = 'new'

        ud = user_details.objects.get(user_id=int(request.session['user_id']))
        panchayat_id = ud.panchayat_id
        ward_no = ud.ward_no
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')


        ued_obj = user_edu_qualification(user_id=int(user_id), course=course, 
                                    institution=institution, university=university, 
                                    certificate_path=certificate_path, percentile=percentile, year=year, status=status)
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
            return redirect('panchayat_home')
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
        kpi = {
            "new_applications": 0,
            "open_applications": 0,
            "user_messages": 0,
            "news_total": 0,
        }
        news_list = []
        latest_messages = []

        try:
            user_id = int(request.session['user_id'])
            pd = panchayat_settings.objects.get(user_id=user_id)
            panchayat_id = pd.id

            app_qs = panchayat_applications.objects.filter(panchayat_id=panchayat_id)
            kpi["new_applications"] = app_qs.filter(status='pending').count()
            kpi["open_applications"] = app_qs.filter(status='open').count()
            kpi["user_messages"] = panchayat_user_messages.objects.filter(panchayat_id=panchayat_id).count()
            kpi["news_total"] = (
                panchayat_news.objects.filter(panchayat_id=panchayat_id).count()
                + ward_news.objects.filter(panchayat_id=panchayat_id).count()
            )

            news_list = panchayat_news.objects.filter(panchayat_id=panchayat_id).order_by('-id')[:5]
            latest_messages = panchayat_user_messages.objects.filter(panchayat_id=panchayat_id).order_by('-id')[:5]
        except Exception:
            pass

        context = {
            "kpi": kpi,
            "news_list": news_list,
            "latest_messages": latest_messages,
        }
        return render(request,'./myapp/panchayat_home.html', context)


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
        return panchayat_login(request)

    member_id = str(request.GET.get('id', '')).strip()
    pd = panchayat_settings.objects.get(user_id=int(request.session['user_id']))
    panchayat_id = pd.id

    if not member_id.isdigit():
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
        context = {'member_list': md_l, 'msg': 'Invalid ward member selection'}
        return render(request, './myapp/panchayat_ward_member_view.html', context)

    md = ward_member_details.objects.filter(id=int(member_id), panchayat_id=panchayat_id).first()
    if md is None:
        md_l = ward_member_details.objects.filter(panchayat_id=panchayat_id)
        context = {'member_list': md_l, 'msg': 'Ward member not found'}
        return render(request, './myapp/panchayat_ward_member_view.html', context)

    user_login.objects.filter(id=md.user_id).delete()
    md.delete()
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

def panchayat_event_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    if request.method == 'POST':
        title = str(request.POST.get('title', '')).strip()
        event_date = str(request.POST.get('event_date', '')).strip()
        event_time = str(request.POST.get('event_time', '')).strip()
        venue = str(request.POST.get('venue', '')).strip()
        descrp = str(request.POST.get('descrp', '')).strip()
        if title and event_date and venue:
            dt = datetime.today().strftime('%Y-%m-%d')
            tm = datetime.today().strftime('%H:%M:%S')
            panchayat_events.objects.create(
                panchayat_id=pd.id,
                title=title,
                event_date=event_date,
                event_time=event_time,
                venue=venue,
                descrp=descrp,
                created_by=user_id,
                dt=dt,
                tm=tm,
                status='active'
            )
            msg = 'Event added'
        else:
            msg = 'Please fill required fields'
        event_list = panchayat_events.objects.filter(panchayat_id=pd.id, status='active').order_by('event_date', 'event_time')
        return render(request, 'myapp/panchayat_event_add.html', {'msg': msg, 'event_list': event_list})
    event_list = panchayat_events.objects.filter(panchayat_id=pd.id, status='active').order_by('event_date', 'event_time')
    return render(request, 'myapp/panchayat_event_add.html', {'msg': '', 'event_list': event_list})

def panchayat_event_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    event_list = panchayat_events.objects.filter(panchayat_id=pd.id, status='active').order_by('event_date', 'event_time')
    return render(request, 'myapp/panchayat_event_view.html', {'event_list': event_list, 'msg': ''})

def panchayat_event_delete(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    try:
        event_id = int(request.GET.get('id', 0))
    except:
        event_id = 0
    if event_id > 0:
        panchayat_events.objects.filter(id=event_id, panchayat_id=pd.id).update(status='deleted')
        msg = 'Event removed'
    else:
        msg = 'Event not found'
    event_list = panchayat_events.objects.filter(panchayat_id=pd.id, status='active').order_by('event_date', 'event_time')
    return render(request, 'myapp/panchayat_event_view.html', {'event_list': event_list, 'msg': msg})

def panchayat_ward_boundary_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    msg = ''
    if request.method == 'POST':
        ward_no = str(request.POST.get('ward_no', '')).strip()
        geojson_data = str(request.POST.get('geojson_data', '')).strip()
        if not ward_no or not geojson_data:
            msg = 'Ward and GeoJSON are required'
        else:
            obj = ward_boundaries.objects.filter(
                panchayat_id=pd.id, ward_no=ward_no, status='active'
            ).first()
            if obj:
                obj.geojson_data = geojson_data
                obj.save()
                msg = 'Ward boundary updated'
            else:
                ward_boundaries.objects.create(
                    panchayat_id=pd.id,
                    ward_no=ward_no,
                    geojson_data=geojson_data,
                    status='active'
                )
                msg = 'Ward boundary added'
    boundary_list = ward_boundaries.objects.filter(panchayat_id=pd.id, status='active').order_by('ward_no')
    return render(request, 'myapp/panchayat_ward_boundary_add.html', {'boundary_list': boundary_list, 'msg': msg})

def panchayat_ward_boundary_delete(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    try:
        bid = int(request.GET.get('id', 0))
    except:
        bid = 0
    if bid > 0:
        ward_boundaries.objects.filter(id=bid, panchayat_id=pd.id).update(status='deleted')
        msg = 'Boundary removed'
    else:
        msg = 'Boundary not found'
    boundary_list = ward_boundaries.objects.filter(panchayat_id=pd.id, status='active').order_by('ward_no')
    return render(request, 'myapp/panchayat_ward_boundary_add.html', {'boundary_list': boundary_list, 'msg': msg})

def panchayat_facility_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    msg = ''
    if request.method == 'POST':
        facility_type = str(request.POST.get('facility_type', '')).strip()
        name = str(request.POST.get('name', '')).strip()
        latitude = str(request.POST.get('latitude', '')).strip()
        longitude = str(request.POST.get('longitude', '')).strip()
        if facility_type and name and latitude and longitude:
            public_facilities.objects.create(
                panchayat_id=pd.id,
                facility_type=facility_type,
                name=name,
                latitude=latitude,
                longitude=longitude,
                status='active'
            )
            msg = 'Facility added'
        else:
            msg = 'Please fill all fields'
    facility_list = public_facilities.objects.filter(panchayat_id=pd.id, status='active').order_by('facility_type', 'name')
    return render(request, 'myapp/panchayat_facility_add.html', {'facility_list': facility_list, 'msg': msg})

def panchayat_facility_delete(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return panchayat_login(request)
    pd = panchayat_settings.objects.filter(user_id=user_id).first()
    if pd is None:
        return panchayat_login(request)
    try:
        fid = int(request.GET.get('id', 0))
    except:
        fid = 0
    if fid > 0:
        public_facilities.objects.filter(id=fid, panchayat_id=pd.id).update(status='deleted')
        msg = 'Facility removed'
    else:
        msg = 'Facility not found'
    facility_list = public_facilities.objects.filter(panchayat_id=pd.id, status='active').order_by('facility_type', 'name')
    return render(request, 'myapp/panchayat_facility_add.html', {'facility_list': facility_list, 'msg': msg})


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
            return redirect('ward_home')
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
        stats = {
            "approvals_pending": 0,
            "user_messages_count": 0,
        }
        covid = {
            "poscase": 0,
            "negcase": 0,
        }
        panchayat = None
        panchayat_news_list = []
        ward_news_list = []

        try:
            user_id = int(request.session['user_id'])
            wd = ward_member_details.objects.get(user_id=user_id)
            panchayat = panchayat_settings.objects.filter(id=wd.panchayat_id).first()

            stats["approvals_pending"] = user_details.objects.filter(
                panchayat_id=wd.panchayat_id,
                ward_no=wd.ward_no,
                status='new'
            ).count()
            stats["user_messages_count"] = ward_user_messages.objects.filter(
                panchayat_id=wd.panchayat_id,
                ward_no=wd.ward_no
            ).count()

            panchayat_news_list = panchayat_news.objects.filter(
                panchayat_id=wd.panchayat_id
            ).order_by('-id')[:5]
            ward_news_list = ward_news.objects.filter(
                panchayat_id=wd.panchayat_id,
                ward_no=wd.ward_no
            ).order_by('-id')[:5]

            latest_covid = ward_covid.objects.filter(
                panchayat_id=wd.panchayat_id,
                ward_no=wd.ward_no
            ).order_by('-id').first()
            if latest_covid:
                covid["poscase"] = latest_covid.poscase or 0
                covid["negcase"] = latest_covid.negcase or 0
        except Exception:
            pass

        context = {
            "stats": stats,
            "covid": covid,
            "panchayat": panchayat,
            "panchayat_news_list": panchayat_news_list,
            "ward_news_list": ward_news_list,
        }
        return render(request,'./myapp/ward_home.html', context)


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

def ward_complaint_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)
    wd = ward_member_details.objects.filter(user_id=user_id).first()
    if wd is None:
        return ward_login(request)
    complaint_list = user_complaints.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no
    ).order_by('-id')
    context = {'complaint_list': complaint_list, 'msg': ''}
    return render(request, 'myapp/ward_complaint_view.html', context)

def ward_complaint_status_update(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)
    wd = ward_member_details.objects.filter(user_id=user_id).first()
    if wd is None:
        return ward_login(request)
    if request.method != 'POST':
        return ward_complaint_view(request)

    try:
        complaint_id = int(request.POST.get('complaint_id', 0))
    except:
        complaint_id = 0
    new_status = str(request.POST.get('status', '')).strip()
    remarks = str(request.POST.get('remarks', '')).strip()
    allowed_statuses = ['Pending', 'In Progress', 'Resolved', 'Rejected']
    if complaint_id <= 0 or new_status not in allowed_statuses:
        complaint_list = user_complaints.objects.filter(
            panchayat_id=wd.panchayat_id, ward_no=wd.ward_no
        ).order_by('-id')
        return render(request, 'myapp/ward_complaint_view.html', {'complaint_list': complaint_list, 'msg': 'Invalid complaint update'})

    c_obj = user_complaints.objects.filter(
        id=complaint_id,
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no
    ).first()
    if c_obj is not None:
        c_obj.status = new_status
        c_obj.remarks = remarks
        c_obj.udt = datetime.today().strftime('%Y-%m-%d')
        c_obj.utm = datetime.today().strftime('%H:%M:%S')
        c_obj.save()
        msg = 'Complaint updated'
    else:
        msg = 'Complaint not found'
    complaint_list = user_complaints.objects.filter(
        panchayat_id=wd.panchayat_id, ward_no=wd.ward_no
    ).order_by('-id')
    return render(request, 'myapp/ward_complaint_view.html', {'complaint_list': complaint_list, 'msg': msg})

def ward_geo_map_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return ward_login(request)
    wd = ward_member_details.objects.filter(user_id=user_id).first()
    if wd is None:
        return ward_login(request)

    boundary_geojson = None
    boundary_obj = ward_boundaries.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no,
        status='active'
    ).first()
    if boundary_obj:
        try:
            boundary_geojson = json.loads(boundary_obj.geojson_data)
        except Exception:
            boundary_geojson = None

    houses = []
    user_qs = user_details.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no
    )
    for u in user_qs:
        lat = str(getattr(u, 'latitude', '') or '').strip()
        lng = str(getattr(u, 'longitude', '') or '').strip()
        if lat and lng:
            houses.append({
                'lat': lat,
                'lng': lng,
                'label': 'House ' + str(u.house_no) + ' - ' + str(u.fname) + ' ' + str(u.lname),
            })

    complaints = []
    complaint_qs = user_complaints.objects.filter(
        panchayat_id=wd.panchayat_id,
        ward_no=wd.ward_no
    ).order_by('-id')
    for c in complaint_qs:
        lat = str(c.latitude or '').strip()
        lng = str(c.longitude or '').strip()
        if lat and lng:
            complaints.append({
                'lat': lat,
                'lng': lng,
                'label': str(c.category) + ': ' + str(c.title) + ' (' + str(c.status) + ')',
            })

    facilities = []
    fac_qs = public_facilities.objects.filter(
        panchayat_id=wd.panchayat_id,
        status='active'
    )
    for f in fac_qs:
        lat = str(f.latitude or '').strip()
        lng = str(f.longitude or '').strip()
        if lat and lng:
            facilities.append({
                'lat': lat,
                'lng': lng,
                'label': str(f.facility_type) + ' - ' + str(f.name),
            })

    context = {
        'boundary_geojson': json.dumps(boundary_geojson) if boundary_geojson else '',
        'houses_json': json.dumps(houses),
        'complaints_json': json.dumps(complaints),
        'facilities_json': json.dumps(facilities),
        'msg': ''
    }
    return render(request, 'myapp/ward_geo_map_view.html', context)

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
        user_input = str(request.POST.get('captcha', '')).strip().upper()
        real_captcha = str(request.session.get('captcha_text', '')).strip().upper()
        request.session.pop('captcha_text', None)
        if not user_input or user_input != real_captcha:
            context = {'msg': 'Invalid CAPTCHA', 'random': random.random()}
            return render(request, 'myapp/employer_login.html', context)
            
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='employer')
        print(len(ul))
        if len(ul) == 1:
            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            return redirect('employer_home')
        else:
            context = {'msg': 'Invalid Credentials', 'random': random.random()}
            return render(request, 'myapp/employer_login.html',context)
    else:
        return render(request, 'myapp/employer_login.html', {'random': random.random()})

def employer_home(request):
    try:
        user_id = int(request.session['user_id'])
        uname = request.session['user_name']
    except:
        return employer_login_check(request)

    stats = {
        "total_searches": 0,
        "today_searches": 0,
        "saved_queries": 0,
        "job_postings": 0,
        "job_applications": 0,
    }
    profile = None
    recent_searches = []
    recent_candidates = []

    try:
        today = datetime.today().strftime('%Y-%m-%d')
        profile = employer_details.objects.filter(user_id=user_id).first()
        search_qs = search_log.objects.filter(user_id=user_id).order_by('-id')

        stats["total_searches"] = search_qs.count()
        stats["today_searches"] = search_qs.filter(dt=today).count()
        stats["saved_queries"] = search_qs.values('search_query').distinct().count()
        employer_job_ids = list(job_postings.objects.filter(emp_id=user_id).values_list('id', flat=True))
        stats["job_postings"] = len(employer_job_ids)
        stats["job_applications"] = job_applications.objects.filter(
            job_id__in=employer_job_ids
        ).exclude(status='withdrawn').count()

        recent_searches = list(search_qs[:5])
        if recent_searches:
            latest_query = (recent_searches[0].search_query or "").replace(',', ' ')
            keywords = [kw.strip() for kw in latest_query.split(' ') if kw.strip()]
            candidate_map = {}
            for keyword in keywords:
                edu_qs = user_edu_qualification.objects.filter(course__icontains=keyword)
                for edu_obj in edu_qs:
                    ud_obj = user_details.objects.filter(user_id=edu_obj.user_id).first()
                    if ud_obj:
                        candidate_map[ud_obj.user_id] = ud_obj
            recent_candidates = list(candidate_map.values())[:5]
    except Exception:
        pass

    context = {
        'uname': uname,
        'stats': stats,
        'profile': profile,
        'recent_searches': recent_searches,
        'recent_candidates': recent_candidates,
    }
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
from .models import job_postings

def employer_job_posting_add(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    if request.method == 'POST':
        job_role = request.POST.get('job_role')
        exp = request.POST.get('exp')
        skillset = request.POST.get('skillset')
        pay_scale = request.POST.get('pay_scale')
        job_descp = request.POST.get('job_descp')
        dt = datetime.today().strftime('%Y-%m-%d')
        tm = datetime.today().strftime('%H:%M:%S')
        jp_obj = job_postings(
            emp_id=user_id,
            job_role=job_role,
            exp=exp,
            skillset=skillset,
            pay_scale=pay_scale,
            job_descp=job_descp,
            dt=dt,
            tm=tm,
            status='open'
        )
        jp_obj.save()
        context = {'msg': 'Job opening added'}
        return render(request, 'myapp/employer_job_posting_add.html', context)

    context = {'msg': ''}
    return render(request, 'myapp/employer_job_posting_add.html', context)

def employer_job_posting_view(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    job_list = job_postings.objects.filter(emp_id=user_id).order_by('-id')
    context = {'job_list': job_list, 'msg': ''}
    return render(request, 'myapp/employer_job_posting_view.html', context)

def employer_job_posting_edit(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    if request.method == 'POST':
        job_id = int(request.POST.get('job_id'))
        jp_obj = job_postings.objects.filter(id=job_id, emp_id=user_id).first()
        if jp_obj is None:
            job_list = job_postings.objects.filter(emp_id=user_id).order_by('-id')
            context = {'job_list': job_list, 'msg': 'Job opening not found'}
            return render(request, 'myapp/employer_job_posting_view.html', context)

        jp_obj.job_role = request.POST.get('job_role')
        jp_obj.exp = request.POST.get('exp')
        jp_obj.skillset = request.POST.get('skillset')
        jp_obj.pay_scale = request.POST.get('pay_scale')
        jp_obj.job_descp = request.POST.get('job_descp')
        jp_obj.status = request.POST.get('status')
        jp_obj.save()

        job_list = job_postings.objects.filter(emp_id=user_id).order_by('-id')
        context = {'job_list': job_list, 'msg': 'Job opening updated'}
        return render(request, 'myapp/employer_job_posting_view.html', context)
    else:
        job_id = int(request.GET.get('id'))
        jp_obj = job_postings.objects.filter(id=job_id, emp_id=user_id).first()
        if jp_obj is None:
            job_list = job_postings.objects.filter(emp_id=user_id).order_by('-id')
            context = {'job_list': job_list, 'msg': 'Job opening not found'}
            return render(request, 'myapp/employer_job_posting_view.html', context)
        context = {'job': jp_obj, 'msg': ''}
        return render(request, 'myapp/employer_job_posting_edit.html', context)

def employer_job_posting_delete(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    job_id = int(request.GET.get('id'))
    deleted_count, _ = job_postings.objects.filter(id=job_id, emp_id=user_id).delete()
    msg = 'Job opening deleted' if deleted_count else 'Job opening not found'
    job_list = job_postings.objects.filter(emp_id=user_id).order_by('-id')
    context = {'job_list': job_list, 'msg': msg}
    return render(request, 'myapp/employer_job_posting_view.html', context)

def employer_job_applications_view(request, msg=''):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    selected_job_id = request.GET.get('job_id', '').strip()
    employer_jobs = list(job_postings.objects.filter(emp_id=user_id).order_by('-id'))
    employer_job_ids = [j.id for j in employer_jobs]

    app_qs = job_applications.objects.filter(
        job_id__in=employer_job_ids
    ).order_by('-id')

    if selected_job_id:
        try:
            selected_job_id_int = int(selected_job_id)
            app_qs = app_qs.filter(job_id=selected_job_id_int)
        except ValueError:
            selected_job_id = ''

    user_ids = list(set(app_qs.values_list('user_id', flat=True)))
    user_map = {
        ud.user_id: ud
        for ud in user_details.objects.filter(user_id__in=user_ids)
    }
    job_map = {j.id: j for j in employer_jobs}

    application_rows = []
    for app_obj in app_qs:
        ud_obj = user_map.get(app_obj.user_id)
        jp_obj = job_map.get(app_obj.job_id)
        applicant_name = (app_obj.applicant_name or '').strip()
        if not applicant_name and ud_obj:
            applicant_name = (str(ud_obj.fname) + ' ' + str(ud_obj.lname)).strip()
        application_rows.append({
            'application': app_obj,
            'job_role': jp_obj.job_role if jp_obj else 'N/A',
            'applicant_name': (applicant_name if applicant_name else 'N/A'),
            'applicant_contact': (app_obj.applicant_contact if app_obj.applicant_contact else (ud_obj.contact if ud_obj else 'N/A')),
            'applicant_email': (app_obj.applicant_email if app_obj.applicant_email else (ud_obj.email if ud_obj else 'N/A')),
            'applicant_ward': ud_obj.ward_no if ud_obj else 'N/A',
            'applicant_house': ud_obj.house_no if ud_obj else 'N/A',
        })

    context = {
        'job_list': employer_jobs,
        'selected_job_id': selected_job_id,
        'application_rows': application_rows,
        'msg': msg,
    }
    return render(request, 'myapp/employer_job_applications_view.html', context)

def employer_job_application_status_update(request):
    try:
        user_id = int(request.session['user_id'])
    except:
        return employer_login_check(request)

    if request.method != 'POST':
        return employer_job_applications_view(request)

    try:
        application_id = int(request.POST.get('application_id', 0))
    except:
        application_id = 0
    new_status = str(request.POST.get('status', '')).strip().lower()
    allowed_statuses = ['applied', 'shortlisted', 'interview', 'selected', 'rejected']

    if application_id <= 0 or new_status not in allowed_statuses:
        return employer_job_applications_view(request, 'Invalid status update request')

    employer_job_ids = job_postings.objects.filter(emp_id=user_id).values_list('id', flat=True)
    app_obj = job_applications.objects.filter(id=application_id, job_id__in=employer_job_ids).first()
    if app_obj is None:
        return employer_job_applications_view(request, 'Application not found')

    if app_obj.status == 'withdrawn':
        return employer_job_applications_view(request, 'Candidate already withdrew this application')

    dt = datetime.today().strftime('%Y-%m-%d')
    tm = datetime.today().strftime('%H:%M:%S')
    app_obj.status = new_status
    app_obj.last_update_dt = dt
    app_obj.last_update_tm = tm
    app_obj.save()
    return employer_job_applications_view(request, 'Application status updated to ' + new_status.title())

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
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 40) # change to path to a valid TTF on your system
    draw = ImageDraw.Draw(image)

    # draw random lines for noise
    for _ in range(5):
        start = (random.randint(0, width), random.randint(0, height))
        end = (random.randint(0, width), random.randint(0, height))
        draw.line([start, end], fill=(100, 100, 100), width=2)

    # Pillow 10+ removed textsize(), so prefer textbbox() and keep a fallback.
    try:
        left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
        text_width = right - left
        text_height = bottom - top
    except AttributeError:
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
