import json
import html
from random import shuffle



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




def clean_input():
    questionlist = []
    with open("test_questions.json", "r", encoding="utf-8") as file:
             data = json.load(file)
             for q in data["results"]:
                 incorrect_ans = []
                 ans = html.unescape(q['correct_answer'])
                 ques = html.unescape(q["question"])
                 for ia in q["incorrect_answers"]:
                    incorrect_ans.append(html.unescape(ia))
                 questionlist.append(Question(ans, ques, incorrect_ans))
             return questionlist
