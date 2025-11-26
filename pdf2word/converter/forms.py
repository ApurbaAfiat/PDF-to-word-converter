from django import forms  ##for users to upload PDF files

class UploadPDFForm(forms.Form):
    pdf_file = forms.FileField(label='Select a PDF file')