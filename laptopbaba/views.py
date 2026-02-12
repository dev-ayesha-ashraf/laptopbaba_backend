from django.http import JsonResponse

def root_message(request):
    return JsonResponse({"message": "Welcome to Laptop Baba API!"})
