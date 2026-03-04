from django.db import models

# Create your models here.
class user_login(models.Model):
    uname = models.CharField(max_length=100)
    passwd = models.CharField(max_length=25)
    u_type = models.CharField(max_length=10)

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

class user_details(models.Model):
    user_id = models.IntegerField()
    fname = models.CharField(max_length=50)
    lname = models.CharField(max_length=50)
    panchayat_id = models.IntegerField()
    house_no = models.CharField(max_length=10)
    ward_no = models.CharField(max_length=10)
    addr = models.CharField(max_length=500)
    district_id = models.IntegerField()
    state_id = models.IntegerField()
    pin = models.CharField(max_length=25)
    gender = models.CharField(max_length=25)
    dob = models.CharField(max_length=10)
    contact = models.CharField(max_length=25)
    email = models.CharField(max_length=250)
    aadhaar_no = models.CharField(max_length=25)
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

class ward_covid(models.Model):
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    ward_no = models.CharField(max_length=25)
    poscase = models.CharField(max_length=25)
    negcase = models.CharField(max_length=500)
    dt = models.CharField(max_length=25)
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

# 13. panchayat_forms - id, form_name, file_path, status
class panchayat_forms(models.Model):
    # - id
    form_name = models.CharField(max_length=100)
    file_path = models.CharField(max_length=500)
    status = models.CharField(max_length=20)

# 14. employer_details - id, user_id, fname, lname, company_name, descp, email, contact, status
class employer_details(models.Model):
    # - id
    user_id = models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    company_name = models.CharField(max_length=200)
    descp = models.CharField(max_length=1000)
    email = models.CharField(max_length=500)
    contact = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

# 15. user_edu_qualification - id, user_id, course, institution, university, percentile, year, status
class user_edu_qualification(models.Model):
    # - id
    user_id = models.IntegerField()
    course_level = models.CharField(max_length=500)
    course = models.CharField(max_length=500)
    institution = models.CharField(max_length=500)
    university = models.CharField(max_length=500)
    certificate_path = models.CharField(max_length=500, default='')
    percentile = models.CharField(max_length=50)
    year = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

# 16. search_log - id, user_id, search_query, dt, tm, status
class search_log(models.Model):
    # - id
    user_id = models.IntegerField()
    search_query = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

# 17. job_postings- id, emp_id, job_role, exp, skillset, pay_scale, job_descp, dt, tm, status
class job_postings(models.Model):
    # id
    emp_id = models.IntegerField()
    job_role = models.CharField(max_length=500)
    exp = models.CharField(max_length=500)
    skillset = models.CharField(max_length=500)
    pay_scale = models.CharField(max_length=100)
    job_descp = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

# 18. panchayat_applications - id, panchayat_id, user_id, form_id, file_path, dt, tm, status
class panchayat_applications(models.Model):
    # - id
    panchayat_id = models.IntegerField()
    user_id = models.IntegerField()
    form_id = models.IntegerField()
    file_path = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

# 19. panchayat_applications_log - id, p_a_id, user_id,remarks,dt,tm, status 
class panchayat_applications_log(models.Model):
    # - id
    p_a_id = models.IntegerField()
    user_id = models.IntegerField()
    remarks = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50) 

# 20. panchayat_applications_certificate - id, p_a_id, user_id,file_path,dt,tm, status 
class panchayat_applications_certificate(models.Model):
    # - id
    p_a_id = models.IntegerField()
    user_id = models.IntegerField()
    file_path = models.CharField(max_length=500)
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50) 

# 21. job_applications - id, job_id, user_id, dt, tm, status
class job_applications(models.Model):
    job_id = models.IntegerField()
    user_id = models.IntegerField()
    resume_path = models.CharField(max_length=500, default='')
    resume_title = models.CharField(max_length=200, default='')
    cover_letter = models.CharField(max_length=2000, default='')
    applicant_name = models.CharField(max_length=200, default='')
    applicant_email = models.CharField(max_length=250, default='')
    applicant_contact = models.CharField(max_length=25, default='')
    eligibility_result = models.CharField(max_length=50, default='')
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    last_update_dt = models.CharField(max_length=50, default='')
    last_update_tm = models.CharField(max_length=50, default='')
    status = models.CharField(max_length=50)

# 22. user_resumes - id, user_id, title, file_path, is_default, dt, tm, status
class user_resumes(models.Model):
    user_id = models.IntegerField()
    title = models.CharField(max_length=200)
    file_path = models.CharField(max_length=500)
    is_default = models.CharField(max_length=10, default='no')
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='active')

# 23. job_bookmarks - id, user_id, job_id, dt, tm, status
class job_bookmarks(models.Model):
    user_id = models.IntegerField()
    job_id = models.IntegerField()
    dt = models.CharField(max_length=50)
    tm = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default='saved')
