import json
import html
from random import shuffle
from urllib.request import urlopen



class Question:
    def __init__(self, ans: str, ques: str, incorrect_ans: list):
        self.ans = ans
        self.incorrect_ans = incorrect_ans
        self.combi_ans = incorrect_ans + [ans]
        self.ques = ques
        shuffle(self.combi_ans)

    def checkans(self, player):
        return self.combi_ans[player-1] == self.ans

    def display(self):
        print(self.ques)
        count = 0
        for a in self.combi_ans:
            count += 1
            print(count, self.combi_ans[count-1])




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

def print_categories():
    categories = """
 9)  General Knowledge             21)  Sports
10)  Entertainment: Books          22)  Geography
11)  Entertainment: Film           23)  History
12)  Entertainment: Music          24)  Politics
13)  Musicals & Theatres           25)  Art
14)  Entertainment: Television     26)  Celebrities
15)  Entertainment: Video Games    27)  Animals
16)  Entertainment: Board Games    28)  Vehicles
17)  Science & Nature              29)  Entertainment: Comics
18)  Science: Computers            30)  Science: Gadgets
19)  Science: Mathematics          31)  Japanese Anime & Manga
20)  Mythology                     32)  Cartoon & Animations
                    33) SURPRISE ME
"""
    print(categories)
