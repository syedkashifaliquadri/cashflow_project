import os
import pandas as pd
from django.shortcuts import render, redirect
from django.conf import settings
from .models import Execution
from .forms import UploadFileForm
from .services import process_cashflow


def upload_view(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES["file"]
            execution = Execution.objects.create(input_file=file)
            return redirect("process", execution.id)
    else:
        form = UploadFileForm()

    return render(request, "upload.html", {"form": form})


def process_view(request, pk):
    execution = Execution.objects.get(id=pk)

    try:
        input_path = execution.input_file.path
        df = process_cashflow(input_path)
        output_path = f"outputs/output_{pk}.csv"
        full_path = os.path.join(settings.MEDIA_ROOT, output_path)
        df.to_csv(full_path, index=False)

        execution.output_file = output_path
        execution.rows_input = len(pd.read_csv(input_path))
        execution.rows_output = len(df)
        execution.status = "SUCCESS"
        execution.save()
    except Exception as e:
        execution.status = "FAILED"
        execution.save()

    return redirect("history")


def history_view(request):
    executions = Execution.objects.all().order_by("-created_at")
    return render(request, "history.html", {"executions": executions})
