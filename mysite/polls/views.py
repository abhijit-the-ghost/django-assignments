from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader

from .models import Question

def index(request):
    # latest_question_list = Question.objects.all()
    # output = ", ".join(question.question_text for question in latest_question_list)
    #
    # return HttpResponse(output)

    latest_question_list = Question.objects.order_by("-pub_date")
    # template = loader.get_template("polls/index.html")

    context = {"latest_question_list": latest_question_list}

    return render(request, "polls/index.html", context)

def detail (request, question_id):
    output = f"You are looking at question {question_id}"
    return HttpResponse(output)


def results(request, question_id):
    output = f"You are looking at the results of question {question_id}"
    return HttpResponse(output)

def vote(request, question_id):
    output = f"You are voting on question {question_id}"
    return HttpResponse(output)

