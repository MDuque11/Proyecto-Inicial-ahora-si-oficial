from django.shortcuts import render
from google import genai 
from django.http import HttpResponse
from .forms import user_form
from pydantic import BaseModel
from django.views.decorators.csrf import csrf_exempt
import tempfile

# Configura el cliente de Gemini usando la clave cargada
client = genai.Client() # Genera un cliente para hacer las llamadas

preguntas = [{"question": "hola", "answers": ["1", "2"], "question_number": "1"},
             {"question": "a", "answers": ["b", "c"], "question_number": "2"}]

class r(BaseModel):
    question: str
    answers: list[str]
    correct_answer_index: int
    question_number: str

@csrf_exempt
def re(request):
    if request.method=="POST":
        correctas = 0
        i = 1
        while i < len(request.POST):
            print(request.POST.get(str(i)))
            print(request.session["correct_answers"][str(i)])
            if request.POST.get(str(i)) == request.session["correct_answers"][str(i)]:
                correctas +=1
            i+=1
        return HttpResponse(correctas)
def pagina(request):
    return render(request, "blanco.html")

def api_request(request):
    if request.method == "POST":
        form = user_form(request.POST, request.FILES)
        if form.is_valid():

            #optimizar esto luego para archivos más grandes
            """
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp_file:
                tmp_file.write(form.cleaned_data["user_file"].read())

            user_file = client.files.upload(file=tmp_file.name)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[
                        "Haz preguntas y respuestas del siguiente archivo según el formato dado",
                        user_file
                        ],
                config={
                    "response_mime_type": "application/json",
                    "response_schema": list[r]
                })
            dumped_model = []
            correct_answers = {}
            for _ in response.parsed:
                q_dict = _.model_dump()
                correct_answers[q_dict["question_number"]] = q_dict["correct_answer_index"]

                del q_dict["question_number"]
                dumped_model.append(q_dict)
            request.session["correct_answers"] = correct_answers"""
            request.session["correct_answers"] = {"1": "1", "2": "0"}
            return render(request, "q.html",{"questions": preguntas})
    return HttpResponse("Form is not valid")