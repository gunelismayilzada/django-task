from django.shortcuts import render, get_object_or_404
from .models import User, Question, Answers
from .forms import AnswerForm

def index(request):
    return render(request, "index.html")
    
def showUsers(request):
    users = User.objects.all()

    context = {
        "adamlar": users
    }

    return render(request, "users.html", context)

def question_list(request):
    questions = Question.objects.all()
    context = {
        "questions": questions
    }
    return render(request, 'questions.html', context)

def question_detail(request, pk):
    question = get_object_or_404(Question, pk=pk)

    if request.method == 'POST':
        form = AnswerForm(request.POST, question=question)
        if form.is_valid():
            selected = form.cleaned_data['answer']
            return render(request, 'question_detail.html', {
                'question': question,
                'form': form,
                'selected': selected,
            })
    else:
        form = AnswerForm(question=question)

    return render(request, 'question_detail.html', {'question': question, 'form': form})