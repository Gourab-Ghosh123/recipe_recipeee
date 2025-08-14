from django.shortcuts import render
from .models import Recipe
import requests  # To call an API....
from django.contrib.auth.decorators import login_required

# Create your views here.

def index(request):
    return render(request , 'index.html')


def search_recipe(request):
    query = request.GET.get('q')    # Get seach term from URL ?q= .....
    db_results = []
    api_results = []
    if query:
        db_results = Recipe.objects.filter(name__icontains=query)  # Searcges the sqlite3 database

        if len(db_results) < 3 :
            api_results = fetch_external_results(query)  # The functions is being defined below we are good dont worry :)


        
        return render(request , 'search_results.html' , {'query' : query , 'db_results' : db_results , 'api_results' : api_results})


'''
# Spoonacular api sadly failed :( , imean it worked fine but its not fully free na , so i wasnt getting the free data everytime cuz idk whcih data is free and which is not


# Function to fetch external recipes from Spoonacular
def fetch_external_results(query):
    try:
        # Choose an api
        url = f"https://api.spoonacular.com/recipes/complexSearch?query={query}&apiKey=3c8335d8c9b840229a0f2915df9627f1"

        # Make the api request(timeout after 5 seconds to avoid hanging)
        response = requests.get(url , timeout = 5 )
        response.raise_for_status()  # Raise an error for bad HTTP status codes

        # Parsing the API response
        data = response.json()
        return [
            {
                'id' : r['id'],
                'title': r['title'],
                'image' : r.get('image' , ''),
                'sourceUrl': r.get('sourceUrl', f"https://spoonacular.com/recipes/{r['id']}"),
            }
            for r in data.get('results' , [])  # Spoonacular returns results under 'results' key
    
        ]
        
    except Exception as e:
        # Handles errors gracefully (if api is down or no internet problem) ;)
        print(f"API Error:{e}")  # Logs the error for debugging
        return [] # Fallback if api fails
'''


# but let's not worry cuz we have one more api haha , the MealDB , its completely free btw ;)

def fetch_external_results(query):
    try:
        # Using TheMealDB (no key needed haha , always works :D)
        url = f"https://www.themealdb.com/api/json/v1/1/search.php?s={query}"
        response = requests.get(url , timeout=5)
        data =response.json()

        return [
            {
                'title' : meal['strMeal'],
                'category' : meal['strCategory'],
                'image' : meal['strMealThumb'],
                'sourceUrl' : meal['strSource'],
                'instructions' : meal['strInstructions']
            }
            for meal in data.get('meals' , [])
        ]
    except Exception as e:
        print(f"API Error : {e}")
        return []

def pasta(request):
    return render(request , 'pasta.html')

def sandwich(request):
    return render(request , 'sandwich.html')

def pizza(request):
    return render(request , 'pizza.html')


def frenchfries(request):
    return render(request , 'frenchfries.html')

def dosa(request):
    return render(request , 'dosa.html')

def cholebhature(request):
    return render(request , 'cholebhature.html')

def biriyani(request):
    return render(request , 'biryani.html')

def gajarhalwa(request):
    return render(request , 'gajarhalwa.html')

