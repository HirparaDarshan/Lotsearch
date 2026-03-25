# views.py
from django.http import JsonResponse
from .models import LotEntry
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt


def home(request):
    if request.method == "POST":
        date = request.POST.get("date")
        customer = request.POST.get("customer")
        lot = request.POST.get("lot")

        if LotEntry.objects.filter(lot_number=lot).exists():
            return JsonResponse({"status": "error", "message": "Lot already exists"})

        LotEntry.objects.create(date=date, customer=customer, lot_number=lot)
        return JsonResponse({"status": "saved"})

    data = LotEntry.objects.all().order_by("date")

    customers = LotEntry.objects.values_list("customer", flat=True).distinct()
    lots = LotEntry.objects.values_list("lot_number", flat=True).distinct()

    return render(
        request,
        "lotsearch/home.html",
        {"data": data, "customers": customers, "lots": lots},
    )


def get_last_data(request):
    customer = request.GET.get("customer")
    lot = request.GET.get("lot")
    date = request.GET.get("date")

    # 🔷 FILTER DATA UPTO DATE
    queryset = LotEntry.objects.all()

    if date:
        queryset = queryset.filter(date__lte=date)

    # 🔁 CUSTOMER → LAST LOT
    if customer:
        last = queryset.filter(customer=customer).order_by("-date", "-id").first()

        return JsonResponse({"lot": last.lot_number if last else ""})

    # 🔁 LOT → CUSTOMER + DATE
    if lot:
        obj = LotEntry.objects.filter(lot_number=lot).first()

        return JsonResponse(
            {
                "customer": obj.customer if obj else "",
                "date": str(obj.date) if obj else "",
            }
        )

    return JsonResponse({})


@csrf_exempt
def delete_row(request):
    if request.method == "POST":
        lot = request.POST.get("lot")

        try:
            obj = LotEntry.objects.get(lot_number=lot)
            obj.delete()
            return JsonResponse({"status": "deleted"})
        except LotEntry.DoesNotExist:
            return JsonResponse({"status": "error"})


def get_dropdown_data(request):
    date = request.GET.get("date")

    queryset = LotEntry.objects.all()

    if date:
        queryset = queryset.filter(date__lte=date)

    customers = list(queryset.values_list("customer", flat=True).distinct())
    lots = list(queryset.values_list("lot_number", flat=True).distinct())

    return JsonResponse({"customers": customers, "lots": lots})
