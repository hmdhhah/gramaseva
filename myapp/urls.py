"""project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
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
from . import views
from django.urls import path

urlpatterns = [
    path('', views.index, name='index'),
    path('index', views.index, name='index2'),
    path('about', views.about, name='about'),
    path('contact', views.contact, name='contact'),

    path('district_list_view', views.district_list_view, name='district_list_view'),
    path('block_list_view', views.block_list_view, name='block_list_view'),
    path('panchayat_list_view', views.panchayat_list_view, name='panchayat_list_view'),
    path('ward_list_view', views.ward_list_view, name='ward_list_view'),
    # path('login/<str:role>/', views.login_view, name='login_view'),

    ############## ADMIN ###################3
    path('admin_login', views.admin_login, name='admin_login'),
    path('admin_changepassword', views.admin_changepassword, name='admin_changepassword'),
    path('admin_logout', views.admin_logout, name='admin_logout'),
    path('admin_home', views.admin_home, name='admin_home'),

    path('admin_state_settings_add', views.admin_state_settings_add, name='admin_state_settings_add'),
    path('admin_state_settings_edit', views.admin_state_settings_edit, name='admin_state_settings_edit'),
    path('admin_state_settings_view', views.admin_state_settings_view, name='admin_state_settings_view'),
    path('admin_state_settings_delete', views.admin_state_settings_delete, name='admin_state_settings_delete'),

    path('admin_district_settings_add', views.admin_district_settings_add, name='admin_district_settings_add'),
    path('admin_district_settings_edit', views.admin_district_settings_edit, name='admin_district_settings_edit'),
    path('admin_district_settings_view', views.admin_district_settings_view, name='admin_district_settings_view'),
    path('admin_district_settings_delete', views.admin_district_settings_delete, name='admin_district_settings_delete'),

    path('admin_block_settings_add', views.admin_block_settings_add, name='admin_block_settings_add'),
    path('admin_block_settings_edit', views.admin_block_settings_edit, name='admin_block_settings_edit'),
    path('admin_block_settings_view', views.admin_block_settings_view, name='admin_block_settings_view'),
    path('admin_block_settings_delete', views.admin_block_settings_delete, name='admin_block_settings_delete'),

    path('admin_panchayat_settings_add', views.admin_panchayat_settings_add, name='admin_panchayat_settings_add'),
    path('admin_panchayat_settings_add2', views.admin_panchayat_settings_add2, name='admin_panchayat_settings_add2'),
    path('admin_panchayat_settings_edit', views.admin_panchayat_settings_edit, name='admin_panchayat_settings_edit'),
    path('admin_panchayat_settings_view', views.admin_panchayat_settings_view, name='admin_panchayat_settings_view'),
    path('admin_panchayat_settings_delete', views.admin_panchayat_settings_delete, name='admin_panchayat_settings_delete'),
    path('admin_panchayat_settings_search', views.admin_panchayat_settings_search, name='admin_panchayat_settings_search'),

    path('admin_panchayat_forms_add', views.admin_panchayat_forms_add, name='admin_panchayat_forms_add'),
    path('admin_panchayat_forms_delete', views.admin_panchayat_forms_delete, name='admin_panchayat_forms_delete'),
    path('admin_panchayat_forms_view', views.admin_panchayat_forms_view, name='admin_panchayat_forms_view'),

    #################### panchayat ############
    path('panchayat_login', views.panchayat_login, name='panchayat_login'),
    path('panchayat_changepassword', views.panchayat_changepassword, name='panchayat_changepassword'),
    path('panchayat_logout', views.panchayat_logout, name='panchayat_logout'),
    path('panchayat_home', views.panchayat_home, name='panchayat_home'),

    path('panchayat_panchayat_settings_edit', views.panchayat_panchayat_settings_edit, name='panchayat_panchayat_settings_edit'),

    path('panchayat_ward_member_add', views.panchayat_ward_member_add, name='panchayat_ward_member_add'),
    path('panchayat_ward_member_edit', views.panchayat_ward_member_edit, name='panchayat_ward_member_edit'),
    path('panchayat_ward_member_view', views.panchayat_ward_member_view, name='panchayat_ward_member_view'),
    path('panchayat_ward_member_delete', views.panchayat_ward_member_delete, name='panchayat_ward_member_delete'),
    path('panchayat_ward_member_search', views.panchayat_ward_member_search, name='panchayat_ward_member_search'),

    path('panchayat_news_add', views.panchayat_news_add, name='panchayat_news_add'),
    path('panchayat_news_view', views.panchayat_news_view, name='panchayat_news_view'),
    path('panchayat_event_add', views.panchayat_event_add, name='panchayat_event_add'),
    path('panchayat_event_view', views.panchayat_event_view, name='panchayat_event_view'),
    path('panchayat_event_delete', views.panchayat_event_delete, name='panchayat_event_delete'),
    path('panchayat_ward_boundary_add', views.panchayat_ward_boundary_add, name='panchayat_ward_boundary_add'),
    path('panchayat_ward_boundary_delete', views.panchayat_ward_boundary_delete, name='panchayat_ward_boundary_delete'),
    path('panchayat_facility_add', views.panchayat_facility_add, name='panchayat_facility_add'),
    path('panchayat_facility_delete', views.panchayat_facility_delete, name='panchayat_facility_delete'),

    path('panchayat_user_messages_view', views.panchayat_user_messages_view, name='panchayat_user_messages_view'),
    path('panchayat_user_messages_reply',views.panchayat_user_messages_reply,name='panchayat_user_messages_reply'),

    path('panchayat_forms_view',views.panchayat_forms_view,name='panchayat_forms_view'),

    path('panchayat_pending_applications_view', views.panchayat_pending_applications_view,name='panchayat_pending_applications_view'),
    path('panchayat_applications_reject', views.panchayat_applications_reject,name='panchayat_applications_reject'),
    path('panchayat_reject_applications_view', views.panchayat_reject_applications_view,name='panchayat_reject_applications_view'),
    path('panchayat_applications_open', views.panchayat_applications_open,name='panchayat_applications_open'),
    path('panchayat_open_applications_view', views.panchayat_open_applications_view,name='panchayat_open_applications_view'),
    path('panchayat_applications_close', views.panchayat_applications_close,name='panchayat_applications_close'),
    path('panchayat_close_applications_view', views.panchayat_close_applications_view,name='panchayat_close_applications_view'),

    path('panchayat_applications_certificate_add', views.panchayat_applications_certificate_add,name='panchayat_applications_certificate_add'),
    path('panchayat_applications_certificate_view', views.panchayat_applications_certificate_view,name='panchayat_applications_certificate_view'),


    ############# WARD MEMBER
    path('ward_login', views.ward_login, name='ward_login'),
    path('ward_changepassword', views.ward_changepassword, name='ward_changepassword'),
    path('ward_logout', views.ward_logout, name='ward_logout'),
    path('ward_home', views.ward_home, name='ward_home'),

    path('ward_member_details_edit', views.ward_member_details_edit,name='ward_member_details_edit'),

    path('ward_member_search', views.ward_member_search, name='ward_member_search'),
    path('ward_user_search', views.ward_user_search, name='ward_user_search'),
    path('ward_user_approval_view', views.ward_user_approval_view, name='ward_user_approval_view'),
    path('ward_user_approve', views.ward_user_approve, name='ward_user_approve'),
    path('ward_user_reject', views.ward_user_reject, name='ward_user_reject'),

    path('ward_panchayat_news_view',views.ward_panchayat_news_view,name='ward_panchayat_news_view'),

    path('ward_news_add', views.ward_news_add, name='ward_news_add'),
    path('ward_news_view', views.ward_news_view, name='ward_news_view'),
    path('ward_news_delete', views.ward_news_delete, name='ward_news_delete'),

    path('ward_covid_add', views.ward_covid_add, name='ward_covid_add'),
    path('ward_covid_view', views.ward_covid_view, name='ward_covid_view'),
    path('ward_covid_delete', views.ward_covid_delete, name='ward_covid_delete'),

    path('ward_user_messages_view', views.ward_user_messages_view, name='ward_user_messages_view'),
    path('ward_user_messages_reply', views.ward_user_messages_reply, name='ward_user_messages_reply'),
    path('ward_complaint_view', views.ward_complaint_view, name='ward_complaint_view'),
    path('ward_complaint_status_update', views.ward_complaint_status_update, name='ward_complaint_status_update'),
    path('ward_geo_map_view', views.ward_geo_map_view, name='ward_geo_map_view'),

    path('ward_panchayat_settings_view', views.ward_panchayat_settings_view, name='ward_panchayat_settings_view'),

    ####### Public User
    path('user_login', views.user_login_check, name='user_login'),
    path('user_logout', views.user_logout, name='user_logout'),
    path('user_home', views.user_home, name='user_home'),
    path('user_job_listings_view', views.user_job_listings_view, name='user_job_listings_view'),
    path('user_job_apply', views.user_job_apply, name='user_job_apply'),
    path('user_job_applications_history', views.user_job_applications_history, name='user_job_applications_history'),
    path('user_job_application_withdraw', views.user_job_application_withdraw, name='user_job_application_withdraw'),
    path('user_saved_jobs_view', views.user_saved_jobs_view, name='user_saved_jobs_view'),
    path('user_job_bookmark_add', views.user_job_bookmark_add, name='user_job_bookmark_add'),
    path('user_job_bookmark_remove', views.user_job_bookmark_remove, name='user_job_bookmark_remove'),
    path('user_resume_versions_view', views.user_resume_versions_view, name='user_resume_versions_view'),
    path('user_resume_set_default', views.user_resume_set_default, name='user_resume_set_default'),
    path('user_details_add', views.user_details_add, name='user_details_add'),
    path('user_details_edit', views.user_details_edit, name='user_details_edit'),
    path('user_changepassword', views.user_changepassword, name='user_changepassword'),

    path('user_ward_member_search', views.user_ward_member_search, name='user_ward_member_search'),
    path('user_ward_news_view', views.user_ward_news_view, name='user_ward_news_view'),
    path('user_panchayat_news_view', views.user_panchayat_news_view, name='user_panchayat_news_view'),
    path('user_ward_covid_view', views.user_ward_covid_view, name='user_ward_covid_view'),

    path('user_panchayat_messages_add', views.user_panchayat_messages_add, name='user_panchayat_messages_add'),
    path('user_panchayat_messages_view', views.user_panchayat_messages_view, name='user_panchayat_messages_view'),
    path('user_panchayat_messages_delete', views.user_panchayat_messages_delete, name='user_panchayat_messages_delete'),

    path('user_ward_messages_add', views.user_ward_messages_add, name='user_ward_messages_add'),
    path('user_ward_messages_view', views.user_ward_messages_view, name='user_ward_messages_view'),
    path('user_ward_messages_delete', views.user_ward_messages_delete, name='user_ward_messages_delete'),
    path('user_complaint_add', views.user_complaint_add, name='user_complaint_add'),
    path('user_complaint_view', views.user_complaint_view, name='user_complaint_view'),
    path('user_event_calendar_view', views.user_event_calendar_view, name='user_event_calendar_view'),

    path('user_panchayat_settings_view',views.user_panchayat_settings_view,name='user_panchayat_settings_view'),
    path('user_panchayat_forms_view', views.user_panchayat_forms_view, name='user_panchayat_forms_view'),
    
    path('user_panchayat_applications_add', views.user_panchayat_applications_add, name='user_panchayat_applications_add'),
    path('user_panchayat_applications_view', views.user_panchayat_applications_view, name='user_panchayat_applications_view'),

    path('user_edu_qualification_add', views.user_edu_qualification_add, name='user_edu_qualification_add'),
    path('user_edu_qualification_delete', views.user_edu_qualification_delete, name='user_edu_qualification_delete'),
    path('user_edu_qualification_view', views.user_edu_qualification_view, name='user_edu_qualification_view'),

    path('user_panchayat_applications_certificate_view', views.user_panchayat_applications_certificate_view,name='user_panchayat_applications_certificate_view'),
    
    ########### Employer

    path('employer_login', views.employer_login_check, name='employer_login'),
    path('employer_logout', views.employer_logout, name='employer_logout'),
    path('employer_home', views.employer_home, name='employer_home'),
    path('employer_details_add', views.employer_details_add, name='employer_details_add'),
    path('employer_details_edit', views.employer_details_edit, name='employer_details_edit'),
    path('employer_changepassword', views.employer_changepassword, name='employer_changepassword'),
    path('employer_job_posting_add', views.employer_job_posting_add, name='employer_job_posting_add'),
    path('employer_job_posting_view', views.employer_job_posting_view, name='employer_job_posting_view'),
    path('employer_job_posting_edit', views.employer_job_posting_edit, name='employer_job_posting_edit'),
    path('employer_job_posting_delete', views.employer_job_posting_delete, name='employer_job_posting_delete'),
    path('employer_job_applications_view', views.employer_job_applications_view, name='employer_job_applications_view'),
    path('employer_job_application_status_update', views.employer_job_application_status_update, name='employer_job_application_status_update'),
    
    path('employer_user_search', views.employer_user_search, name='employer_user_search'),
    path('employer_search_log_view', views.employer_search_log_view,name='employer_search_log_view'),
    path('employer_user_search_2', views.employer_user_search_2,name='employer_user_search_2'),
    path('employer_user_edu_qualification_view', views.employer_user_edu_qualification_view,name='employer_user_edu_qualification_view'),

    ##########################
    path('captcha/', views.captcha_image, name='captcha_image'),
]
