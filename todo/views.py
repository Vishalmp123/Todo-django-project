from django.shortcuts import render,redirect
from django.views import View
from todo.forms import TodoForm
from todo.models import TodoModel
from django.contrib import messages

# Create your views here.

class UserHomeView(View):
    def get(self,request):
        return render(request,"userHome.html")
    
class AddTodoView(View):
    def get(self,request):
        form=TodoForm()
        return render(request,"addTodo.html",{"form":form})
    def post(self,request):
        form_data=TodoForm(data=request.POST)
        userobj=request.user
        if form_data.is_valid():
            todo=form_data.save(commit=False)
            todo.user=userobj
            todo.save()
            messages.success(request,"Task Added.")
            return redirect('uhome')
        messages.error(request,"To do not added!")
        return render(request,"addTodo.html",{"form":form_data})
    

class TodoListView(View):
    def get(self,request):
        todoqs=TodoModel.objects.filter(user=request.user)
        return render(request,"todoview.html",{"data":todoqs})
    

class DeleteTodoView(View):
    def get(self,request,**kwargs):
        tid=kwargs.get('tid')
        tdel=TodoModel.objects.get(id=tid)
        tdel.delete()
        messages.success(request,"Deleted Successfully")
        return redirect('tlist')


class EditTodoView(View):

    def get(self, request, tid,**kwargs):
        todo = TodoModel.objects.get(id=tid)  
        form = TodoForm(instance=todo)
        return render(request, "edittodo.html", {"form": form})

    def post(self, request, tid):
        todo = TodoModel.objects.get(id=tid)  
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()
            messages.success(request,"Successfully Update.")
            return redirect("tlist")

        return render(request, "edittodo.html", {"form": form})

# class UpdateStatusView(View):
#     def get(self,request,**kwargs):
#         tid=kwargs.get('tid')
#         tup=TodoModel.objects.get(id=tid)
#         tup.status="Completed"
#         tup.save()
#         return redirect('tlist')
    
# class CancelStatusView(View):
#     def get(self,request,**kwargs):
#         tid=kwargs.get('tid')
#         tup=TodoModel.objects.get(id=tid)
#         tup.status="Cancelled"
#         tup.save()
#         return redirect('tlist')


class UpdatestatusView(View):
    def get(self,request,**kwargs):
        tid=kwargs.get('tid')
        todo=TodoModel.objects.get(id=tid)
        status=kwargs.get('status')
        todo.status=status
        todo.save()
        return redirect('tlist')
