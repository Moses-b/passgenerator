from django.shortcuts import render
import random
import string

def home(request):
    # On redirige vers la page de génération directement
    return render(request, 'password.htm')

def passgen(request):
    # On récupère la longueur choisie dans le formulaire (par défaut 12)
    length = int(request.GET.get('length', 12))
    
    # On utilise string pour un code plus propre
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    password = "".join(random.choice(characters) for _ in range(length))
    
    return render(request, 'password.htm', {'password': password, 'length': length})