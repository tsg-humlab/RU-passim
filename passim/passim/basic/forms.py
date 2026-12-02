"""
Definition of forms for the BASIC app.
"""

from django import forms
from .widgets import MultipleFileField


# =============== My own form classes ==========================

class BasicModelForm(forms.ModelForm):

    def is_valid(self):
        # Do default is valid
        valid = super(BasicModelForm, self).is_valid()

        # If it's False, return
        if valid: 

            # Otherwise: try myself.
            cd = self.cleaned_data

            if not cd is None:
                for k,v in cd.items():
                    if isinstance(v,str) and "<script" in v:
                        # provide an appropriate warning message
                        valid = False
                        self.errors[k] = "Don't include JS in a text field"
                        # break
        # Return what we have
        return valid


class BasicSimpleForm(forms.Form):

    def is_valid(self):
        # Do default is valid
        valid = super(BasicSimpleForm, self).is_valid()

        # If it's False, return
        if valid: 

            # Otherwise: try myself.
            cd = self.cleaned_data

            if not cd is None:
                for k,v in cd.items():
                    if isinstance(v,str) and "<script" in v:
                        # provide an appropriate warning message
                        valid = False
                        self.errors[k] = "Don't include JS in a text field"
                        # break
        # Return what we have
        return valid


class BasicUploadFileForm(BasicSimpleForm):
    """This is for uploading just one file"""

    file_source = forms.FileField(label="Specify which file should be loaded")

    def is_valid(self):
        # Do default is valid
        valid = super(BasicUploadFileForm, self).is_valid()

        # If it's False, return
        if valid: 

            # Otherwise: try myself.
            cd = self.cleaned_data

            if not cd is None:
                for k,v in cd.items():
                    if isinstance(v,str) and "<script" in v:
                        # provide an appropriate warning message
                        valid = False
                        self.errors[k] = "Don't include JS in a text field"
                        # break
        # Return what we have
        return valid


class BasicUploadFilesForm(BasicSimpleForm):
    """This is for uploading multiple files"""

    files_field = MultipleFileField(label="Specify which file(s) should be loaded")

    def is_valid(self):
        # Do default is valid
        valid = super(BasicUploadFilesForm, self).is_valid()

        # If it's False, return
        if valid: 

            # Otherwise: try myself.
            cd = self.cleaned_data

            if not cd is None:
                for k,v in cd.items():
                    if isinstance(v,str) and "<script" in v:
                        # provide an appropriate warning message
                        valid = False
                        self.errors[k] = "Don't include JS in a text field"
                        # break
        # Return what we have
        return valid

