from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import HttpResponse, JsonResponse

from .models import SubscriptionPlan, Subscription, Payment

# Create your views here.

# ============================
# 1️⃣ List all subscription plans
# ============================
def subscription_plans(request):
    plans = SubscriptionPlan.objects.all()
    return render(request, "subscriptions/plans.html", {"plans": plans})

# ============================
# 2️⃣ Subscribe a user to a plan
# ============================
@login_required
def subscribe_to_plan(request, plan_id):
    plan = get_object_or_404(SubscriptionPlan, id=plan_id)

    # Calculate end date
    end_date = timezone.now() + timezone.timedelta(days=plan.duration_days)

    # Create Subscription
    subscription = Subscription.objects.create(
        user=request.user,
        plan=plan,
        start_date=timezone.now(),
        end_date=end_date,
        is_active=True,
        status='active'
    )

    # OPTIONAL: Redirect to payment page or dashboard
    return redirect('subscriptions:user_subscriptions')

# ============================
# 3️⃣ List subscriptions of logged-in user
# ============================
@login_required
def user_subscriptions(request):
    subscriptions = Subscription.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "subscriptions/user_subscriptions.html", {"subscriptions": subscriptions})

# ============================
# 4️⃣ Payments of logged-in user
# ============================
@login_required
def user_payments(request):
    payments = Payment.objects.filter(user=request.user).order_by('-paid_at')
    return render(request, "subscriptions/user_payments.html", {"payments": payments})

# ============================
# 5️⃣ Check subscription validity (helper)
# ============================
@login_required
def check_subscription(request):
    active_sub = Subscription.objects.filter(
        user=request.user, 
        is_active=True, 
        end_date__gt=timezone.now()
    ).first()
    
    if active_sub:
        return JsonResponse({
            "status": "active",
            "plan": active_sub.plan.name,
            "expires": active_sub.end_date
        })
    else:
        return JsonResponse({"status": "inactive"})
