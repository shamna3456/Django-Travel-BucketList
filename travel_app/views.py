from django.shortcuts import render,redirect
from django.views import View
from django.views.generic import TemplateView,FormView,ListView,DetailView,DeleteView
from .forms import RegiForm,LogForm,DestinationForm,EditDestinationForm
from .models import Destination
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.db.models import Case, When, IntegerField
from django.urls import reverse_lazy
# Create your views here.
class Home(TemplateView):
    template_name='index.html'
class RegiView(FormView):
    form_class=RegiForm
    template_name='regi.html'

    def post(self,request):
        form=RegiForm(request.POST)
        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)
            messages.success(request,"Registration Successfull!!!")
            return redirect('login')

class LogView(FormView):
    form_class=LogForm
    template_name='log.html'
    def post(self,request):
        name=request.POST.get("username")
        pswrd=request.POST.get("password")
        user=authenticate(request,username=name,password=pswrd)
        if user:
            login(request,user)
            messages.success(request,f" Hello {request.user} Welcome to Travel Explorer.Save Your Dream Destinations!!!")
            return redirect('user')
        else:
            messages.error(request,'Incorrect Credentials!!!')
            return redirect('login')
class UsepageView(TemplateView):
    template_name='userpage.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["list"] = Destination.objects.filter(user=self.request.user).order_by( Case(
                When(Status='Not Visited', then=0),
                default=1,
                output_field=IntegerField()
            ),
            'Date' )
        return context
    

class AddView(FormView):
    form_class=DestinationForm
    template_name='add.html'
    def post(self,request):
        print(request.user)
        form=DestinationForm(request.POST,request.FILES)
        if form.is_valid():
            Destination.objects.create(**form.cleaned_data,user=request.user)
            messages.success(request,'Your Destination is Addedd successfully')
            return redirect('user')
        else:
             return redirect('add')

class oneview(DetailView):
    template_name='view.html'
    model=Destination
    context_object_name='travel'
    pk_url_kwarg='id'

class EditList(View):
    def get(self,request,*args, **kwargs):
        dest=Destination.objects.get(id=kwargs.get('id'))
        form=EditDestinationForm(instance=dest)
        return render(request,'update.html',{'form':form})
    def post(self,request,*args, **kwargs):
        destinate=Destination.objects.get(id=kwargs.get('id'))
        dest=request.POST.get('Destination_Name')
        desc=request.POST.get('Description')
        price=request.POST.get('Price')
        img=request.FILES.get('Image')
        stat=request.POST.get('Status')

        destinate.Destination_Name=dest
        destinate.Description=desc
        destinate.Price=price
        if img:
            destinate.Image=img
        destinate.Status=stat
        destinate.save()
        messages.success(request,f'Destination <b>{dest}</b> Updated!!!')
        return redirect('detail',id=destinate.id)
        

class DelTravel(DeleteView):
    template_name='delete.html'
    model=Destination
    pk_url_kwarg='id'
    success_url=reverse_lazy('user')

class Logout(View):
    def get(self,request):
        logout(request)
        messages.success(request,'Logout Successfull')
        return redirect('home')