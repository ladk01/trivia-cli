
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
