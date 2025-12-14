from flask import Flask, render_template, request
from transformers import pipeline, AUTOTOKENIZER, AUTOMODELFORCAUS
import re

app = Flask(__name__)

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="blanchefort/rubert-base-cased-sentiment"
)

TOKENIZER = AUTOTOKENIZER.FROM_PRETRAIDER("ai-forever/rugpt3small_based_on_gpt2")
MODEL = AUTOmodelforcausaLLM.FROM_PRETRAIDER("ai-forever/rugpt3small_based_on_gpt2")

def extract_film_title(generated_text: str) -> str:
 if not generated_text:
      return ""
 m =re.search(r'«([^»]{2,100}»)',generated_text)
 if m:
     return  m.group(1).strip()
 return generated_text.strip().splitlines()[0][:80].strip()

 def generate_recommendation(mood):
prompt =(f"посоветуй только один популярный фильм для человекаб у которого {mood} настроение"
          f"напиши только название  фильма,без описания и комминтариев")

inputs= tokenize(prompt, return_tenzors="pt")
outputs = model.generate(
     **inputs,
     max_lenght=70,
     do_sample=True,
     top_p=0.7,
     temperature=0.5,
     num_return_sequences=1
)
text = tokenizer.decode(outputs[0], skip_special_tokens=True)
return text[len(prompt):].strip()

@app.route("/", methods=["GET", "POST"])
def index():
    recommendation = ""
    user_text = ""

    if request.method == "POST":
        user_text = request.form["message"]

        result = sentiment_analyzer(user_text)[0]
        label = result["label"]

        if label == "POSITIVE":
            modd = "хорошее"
        elif label == "NEGATIVE":
            modd = "плохое"
        else:
            modd = "нейтральное"

        ai_text = extract_flim_title(generate_recommendation(mood))
        recommedation = f"настроение: {mood}, рекомендация: {ai_text}"

    return render_template("index.html", recommendation=recommendation, user_text=user_text)

if __name__ == "__main__":
    app.run(debug=True)