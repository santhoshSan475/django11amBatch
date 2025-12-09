from django import forms

class registerForm(forms.Form):
    FirstName = forms.CharField(max_length=200)
    LastName = forms.CharField(max_length=200)
    phone = forms.IntegerField()
    emailAddress = forms.CharField(max_length=200)
    password = forms.CharField(max_length=200)
    confirmPassword = forms.CharField(max_length=200)



class SampleForm(forms.Form):
    Name = forms.CharField(max_length=100,initial="santhosh",help_text="name",label="MyFirstName")
    price = forms.FloatField()
    password = forms.CharField(min_length=10,max_length=200,widget=forms.PasswordInput, required=True)
    email = forms.EmailField()
    file = forms.FileField()
    image = forms.ImageField()
    date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    time = forms.TimeField()
    dateAndTime = forms.DateTimeField()
    description = forms.CharField(min_length=100, max_length=1000, widget=forms.Textarea)
    gender = forms.ChoiceField(choices=[("m","male"),("f","female"),("o","others")],widget=forms.RadioSelect)
    qualification = forms.ChoiceField(choices=[("csc","cs"),("Bca","computer application"),("bsc.cs","computer science")])
    course = forms.MultipleChoiceField(choices=[("html","html"),("css","css"),("javascript","javascript"),("python","python"),("django","django")])
    terms = forms.BooleanField(label="I agree the terms & conditions")

