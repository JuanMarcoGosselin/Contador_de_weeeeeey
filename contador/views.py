from django.shortcuts import render

def home(request):
    word_count = None
    short_text = ''

    if request.method == 'POST':
        short_text = request.POST.get('short_text', '')
        long_text = request.POST.get('long_text', '')

        # Contar SOLO las palabras del texto largo
        word_count = len(long_text.split())

    context = {
        'short_text': short_text,
        'word_count': word_count,
    }

    return render(request, 'Home.html', context)


def Leaderboard(request): 
        return render(request, 'Leaderboard.html')

