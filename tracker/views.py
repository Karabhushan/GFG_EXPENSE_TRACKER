from django.shortcuts import render,redirect
from .models import CurrentBalance,TrackingHistory
from django.db.models import Sum
from django.contrib import messages


# Create your views here.
def index(request):
    if request.method =="POST":
        description=request.POST.get('description')
        amount=float(request.POST.get('amount'))

        balance,created=CurrentBalance.objects.get_or_create(id=1)
        expense_type="CREDIT"
        if float(amount)<0:
            
            expense_type="DEBIT"
        if float(amount==0):
            messages.success(request,"Amount cannot be zero")
            return redirect('/')
        tracking_history=TrackingHistory.objects.create(

            amount=amount,
            expense_type=expense_type,
            current_balance=balance,   
            description=description)
        
        balance.current_balance += float(tracking_history.amount)
        balance.save()
       
        return redirect('/')
    transactions=TrackingHistory.objects.all().order_by('-created_at')
    balance,created=CurrentBalance.objects.get_or_create(id=1)
    income=0
    expense=0
    for tracking_history in TrackingHistory.objects.all():
        if tracking_history.expense_type == "CREDIT":
            income += tracking_history.amount
        else:
            expense+= tracking_history.amount    

    context={'income':income,'expense':expense,'transactions':transactions,'balance':balance}
    return render(request,'index.html',context)

def delete_transaction(request,id):
    tracking_history=TrackingHistory.objects.filter(id=id)
    if tracking_history.exists():
         balance,created=CurrentBalance.objects.get_or_create(id=1)
         tracking_history=tracking_history[0]
         balance.current_balance=balance.current_balance - tracking_history.amount
         balance.save() 
    tracking_history.delete()
    return redirect('/')