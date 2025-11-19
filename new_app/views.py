from django.shortcuts import render, redirect

from new_app.forms import ClientForm, Loginregister


# Create your views here.
def home(request):
    return render(request,"home.html")


def client_add(request):

        if request.method == 'POST':
            form1 = ClientForm(request.POST)
            login_form = Loginregister(request.POST)
            if form1.is_valid() and login_form.is_valid():
                client = login_form.save(commit=False)
                client.is_customer = True
                client.save()

                user1 = form1.save(commit=False)
                user1.user = client
                user1.save()
                return redirect('clientregisteration')


        else:
            form = ClientForm()
            login_form = Loginregister()
        return render(request,"login/clientregisteration.html",{"form":form,"login_form": login_form})
