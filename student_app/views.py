from django.shortcuts import render

# Create your views here.

from django.views.generic import View

from student_app.models import StudentModel

class AddStudentView(View):

    def get(self,request):

        return render(request,"add_student.html")
    
    def post(self,request):

        StudentModel.objects.create(name=request.POST.get("student_name"),
                                    email=request.POST.get("student_email"),
                                    age=request.POST.get("student_age"),
                                    course=request.POST.get("student_course"))
        
        return render(request,"add_student.html")

class StudentListView(View):

    def get(self,request):

        student_data=StudentModel.objects.all()

        return render(request,"student_list.html",{'student_data':student_data})
    
class StudentUpdateView(View):

    def get(self,request,**kwargs):

        update_id=kwargs.get("pk")

        student_data=StudentModel.objects.get(id=update_id)

        return render(request,"update_student.html",{"student_data":student_data})
    
    def post(self,request,**kwargs):

        update_id=kwargs.get("pk")

        student_data=StudentModel.objects.get(id=update_id)

        student_data.name=request.POST.get("student_name")

        student_data.email=request.POST.get("student_email")

        student_data.age=request.POST.get("student_age")
        
        student_data.course=request.POST.get("student_course")

        student_data.save()
        
        return render(request,"update_student.html",{"student_data":student_data})
    

class DeleteStudentView(View):

    def get(self,request,**kwargs):

        delete_id=kwargs.get("pk")

        student_data=StudentModel.objects.get(id=delete_id)

        student_data.delete()

        return render(request,"add_student.html",{"student_data":student_data})
    

class StudentRetrieveView(View):

    def get(self,request,**kwargs):

        retrieve_id=kwargs.get("pk")

        student_data=StudentModel.objects.get(id=retrieve_id)

        return render(request,"retrieve.html",{"student_data":student_data})

