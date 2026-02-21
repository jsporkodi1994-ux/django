from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment
import razorpay
from django.conf import settings

@login_required
def dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    return render(request, "dashboard.html", {"enrollments": enrollments})


@login_required
def enroll(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect("dashboard")


@login_required
def create_payment(request, course_id):
    course = Course.objects.get(id=course_id)

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    order = client.order.create({
        "amount": int(course.price * 100),
        "currency": "INR",
        "payment_capture": "1"
    })

    return render(request, "payment.html", {
        "order": order,
        "course": course,
        "key": settings.RAZORPAY_KEY_ID
    })