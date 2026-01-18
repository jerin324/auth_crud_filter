from django.shortcuts import render

from myapp.models import subjectModel

def subject_list(req):
    cse_data=subjectModel.objects.filter(dept_type='cse')
    eee_data=subjectModel.objects.filter(dept_type='eee')
    civil_data=subjectModel.objects.filter(dept_type='civil')
    
    dept=req.GET.get('dept_type')
    if dept:
        dept_type=subjectModel.objects.filter(dept_type=dept)
    else:
        dept_type=subjectModel.objects.all()
    context={
        'cse_data':cse_data,
        'eee_data':eee_data,
        'civil_data':civil_data,
        'dept_type':dept_type
    }
    
    return render(req,'subject_list.html',context)
