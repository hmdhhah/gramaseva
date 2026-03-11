from django.db import models


class user_login(models.Model):
    uname = models.CharField(max_length=100)
    passwd = models.CharField(max_length=25)
    u_type = models.CharField(max_length=10)


class user_details(models.Model):
    user_id = models.IntegerField()
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    gender = models.CharField(max_length=25)
    district_id = models.IntegerField()
    addr = models.CharField(max_length=500)
    pin = models.CharField(max_length=25)
    contact = models.CharField(max_length=25)
    email = models.CharField(max_length=250)
    aadhaar_no = models.CharField(max_length=25)
    dob = models.CharField(max_length=10)
    house_no = models.CharField(max_length=10)
    panchayat_id = models.IntegerField()
    state_id = models.IntegerField()
    status = models.CharField(max_length=25)
    ward_no = models.CharField(max_length=10)
    latitude = models.CharField(max_length=50, default='')
    longitude = models.CharField(max_length=50, default='')


class state_settings(models.Model):
    state_name = models.CharField(max_length=50)
    state_code = models.CharField(max_length=10)


class district_settings(models.Model):
    state_id = models.IntegerField()
    district_name = models.CharField(max_length=50)
    district_code = models.CharField(max_length=10)


class block_settings(models.Model):
    district_id = models.IntegerField()
    block_name = models.CharField(max_length=50)
    block_code = models.CharField(max_length=10)


class panchayat_settings(models.Model):
    block_id = models.IntegerField()
    user_id = models.IntegerField()
    panchayat_name = models.CharField(max_length=50)
    panchayat_code = models.CharField(max_length=10)
    addr = models.CharField(max_length=500)
    pin = models.CharField(max_length=25)
    pre_name = models.CharField(max_length=50)
    pre_contact = models.CharField(max_length=25)
    pre_email = models.CharField(max_length=250)
    sec_name = models.CharField(max_length=50)
    sec_contact = models.CharField(max_length=25)
    sec_email = models.CharField(max_length=250)
    ward_count = models.CharField(max_length=10)
    status = models.CharField(max_length=25)


class ward_member_details(models.Model):
    user_id = models.IntegerField()
    panchayat_id = models.IntegerField()
    ward_no = models.CharField(max_length=10)
    member_name = models.CharField(max_length=50)
    addr = models.CharField(max_length=500)
    pin = models.CharField(max_length=25)
    contact = models.CharField(max_length=25)
    email = models.CharField(max_length=250)
    status = models.CharField(max_length=25)


class panchayat_news(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    title = models.CharField(max_length=25)
    descrp = models.CharField(max_length=500)
    file_name = models.CharField(max_length=250)
    dt = models.CharField(max_length=25)
    tm = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class ward_news(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    title = models.CharField(max_length=25)
    descrp = models.CharField(max_length=500)
    file_name = models.CharField(max_length=250)
    dt = models.CharField(max_length=25)
    tm = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class ward_news_user_messages(models.Model):
    ward_news_id = models.IntegerField()
    user_id = models.IntegerField()
    remarks = models.CharField(max_length=250)
    dt = models.CharField(max_length=25)
    tm = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class panchayat_user_messages(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    title = models.CharField(max_length=50)
    message = models.CharField(max_length=500)
    dt = models.CharField(max_length=25)
    tm = models.CharField(max_length=25)
    remarks = models.CharField(max_length=500)
    rdt = models.CharField(max_length=25)
    rtm = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class ward_user_messages(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    title = models.CharField(max_length=50)
    message = models.CharField(max_length=500)
    dt = models.CharField(max_length=25)
    tm = models.CharField(max_length=25)
    remarks = models.CharField(max_length=500)
    rdt = models.CharField(max_length=25)
    rtm = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class ward_covid(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    poscase = models.CharField(max_length=25)
    negcase = models.CharField(max_length=500)
    dt = models.CharField(max_length=25)
    status = models.CharField(max_length=25)


class employer_details(models.Model):
    user_id = models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    company_name = models.CharField(max_length=200)
    descp = models.CharField(max_length=1000)
    email = models.CharField(max_length=500)
    contact = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class job_postings(models.Model):
    emp_id = models.IntegerField()
    job_role = models.CharField(max_length=500)
    exp = models.CharField(max_length=500)
    skillset = models.CharField(max_length=500)
    pay_scale = models.CharField(max_length=100)
    job_descp = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class panchayat_forms(models.Model):
    form_name = models.CharField(max_length=100)
    file_path = models.CharField(max_length=500)
    status = models.CharField(max_length=20)


class panchayat_applications(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    form_id = models.IntegerField()
    file_path = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class panchayat_applications_log(models.Model):
    p_a_id = models.IntegerField()
    user_id = models.IntegerField()
    remarks = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class panchayat_applications_certificate(models.Model):
    p_a_id = models.IntegerField()
    user_id = models.IntegerField()
    file_path = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class search_log(models.Model):
    user_id = models.IntegerField()
    search_query = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)


class user_edu_qualification(models.Model):
    user_id = models.IntegerField()
    course_level = models.CharField(max_length=500)
    course = models.CharField(max_length=500)
    institution = models.CharField(max_length=500)
    university = models.CharField(max_length=500)
    percentile = models.CharField(max_length=50)
    year = models.CharField(max_length=50)
    status = models.CharField(max_length=50)
    certificate_path = models.CharField(max_length=500, default='')


class job_applications(models.Model):
    job_id = models.IntegerField()
    user_id = models.IntegerField()
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)
    resume_path = models.CharField(max_length=500, default='')
    last_update_dt = models.CharField(max_length=50, default='')
    last_update_tm = models.CharField(max_length=50, default='')
    applicant_contact = models.CharField(max_length=25, default='')
    applicant_email = models.CharField(max_length=250, default='')
    applicant_name = models.CharField(max_length=200, default='')
    cover_letter = models.CharField(max_length=2000, default='')
    eligibility_result = models.CharField(max_length=50, default='')
    resume_title = models.CharField(max_length=200, default='')


class job_bookmarks(models.Model):
    user_id = models.IntegerField()
    job_id = models.IntegerField()
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='saved')


class user_resumes(models.Model):
    user_id = models.IntegerField()
    title = models.CharField(max_length=200)
    file_path = models.CharField(max_length=500)
    is_default = models.CharField(max_length=10, default='no')
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='active')


class user_complaints(models.Model):
    user_id = models.IntegerField()
    panchayat_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    category = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    descrp = models.CharField(max_length=1000)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='Pending')
    remarks = models.CharField(max_length=1000, default='')
    udt = models.CharField(max_length=50, default='')
    utm = models.CharField(max_length=50, default='')
    google_map_link = models.CharField(max_length=1000, default='')
    latitude = models.CharField(max_length=50, default='')
    longitude = models.CharField(max_length=50, default='')


class panchayat_events(models.Model):
    panchayat_id = models.IntegerField()
    title = models.CharField(max_length=200)
    event_date = models.CharField(max_length=20)
    event_time = models.CharField(max_length=20)
    venue = models.CharField(max_length=250)
    descrp = models.CharField(max_length=1000)
    created_by = models.IntegerField()
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='active')


class ward_boundaries(models.Model):
    panchayat_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    geojson_data = models.CharField(max_length=5000)
    status = models.CharField(max_length=50, default='active')


class public_facilities(models.Model):
    panchayat_id = models.IntegerField()
    facility_type = models.CharField(max_length=100)
    name = models.CharField(max_length=200)
    latitude = models.CharField(max_length=50)
    longitude = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='active')
