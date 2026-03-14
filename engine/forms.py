from django import forms


class UploadFileForm(forms.Form):
    file = forms.FileField(label="Upload Employee CSV")

    def clean_file(self):
        file = self.cleaned_data['file']

        if not file.name.endswith('.csv'):
            raise forms.ValidationError("Only CSV files are allowed.")

        if file.content_type not in ['text/csv', 'application/vnd.ms-excel']:
            raise forms.ValidationError("Invalid file format.")

        return file
