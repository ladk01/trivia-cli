import json
import html
from urllib.request import urlopen
from question import Question

def clean_input(url):
    questionlist = []
    with urlopen(url) as file:
             data = json.load(file)
             if data["response_code"] != 0:
                 if data["response_code"] == 1:
                     raise Exception("Not enough questions in category try smaller amount.")
                 raise Exception("wrong response code try again!")
             for q in data["results"]:
                 incorrect_ans = []
                 ans = html.unescape(q['correct_answer'])
                 ques = html.unescape(q["question"])
                 for ia in q["incorrect_answers"]:
                    incorrect_ans.append(html.unescape(ia))
                 questionlist.append(Question(ans, ques, incorrect_ans))
             return questionlist

def url_cons(amount, category=None):
    if category == 33:
        print("RANDOM IT IS BITCH")
        url = f"https://opentdb.com/api.php?amount={amount}&type=multiple"
    else:
        url = f"https://opentdb.com/api.php?amount={amount}&category={category}&type=multiple"
    return url
