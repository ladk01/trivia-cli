from urllib.error import URLError
from api import url_cons, clean_input
from leaderboard import write_leaderboard,leaderboard_worthy, print_leaderboard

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



def print_banner():
    banner = r"""
=========================a==================================================
 ████████╗██████╗ ██╗██╗   ██╗██╗ █████╗      ██████╗██╗     ██╗
 ╚══██╔══╝██╔══██╗██║██║   ██║██║██╔══██╗    ██╔════╝██║     ██║
    ██║   ██████╔╝██║██║   ██║██║███████║    ██║     ██║     ██║
    ██║   ██╔══██╗██║╚██╗ ██╔╝██║██╔══██║    ██║     ██║     ██║
    ██║   ██║  ██║██║ ╚████╔╝ ██║██║  ██║    ╚██████╗███████╗██║
    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝  ╚═╝╚═╝  ╚═╝     ╚═════╝╚══════╝╚═╝
===========================================================================
"""
    print(banner)



def questionloop(key):
    score = 0
    print()
    for ques in key :
        ques.display()
        print()
        player = input("what is your answer?: ")
        while player not in ["1","2","3","4"]:
            ques.display()
            print()
            player = input("what is your answer?: ")
        if ques.checkans(int(player)):
            print()
            print("correct!")
            print()
            score += 50
        else:
            print()
            print("incorrect")
            print()
    print(f"FINAL SCORE: {score}")
    return score



def main():
    print_banner()
    choice = input("freeplay or arcade?\n1) freeplay\n2) Arcade\nChoice: ")
    while choice.isdigit() == False or int(choice) not in range(1,3):
        choice = input("free play or arcade?\n1) freeplay\n2) Arcade/nChoice: ")
    if int(choice) == 2:
        url = url_cons(20,33)
    else:
        print_categories()
        cat = input("Category?: ")
        while cat.isdigit() == False or int(cat) not in range(9,34):
            print_categories()
            cat = input("Category?: ")

        amount = input("amount of questions?: ")
        while amount.isdigit() == False or int(amount) not in range (1,51):
            amount = input("amount of questions?: ")
        url = url_cons(amount, int(cat))
    try:
      key = clean_input(url)
    except URLError:
        print("couldnt reach the trivia server, check your internet connection and try again.")
        return
    except Exception as e:
        print(e)
        return

    score = questionloop(key)
    if int(choice) == 2 and leaderboard_worthy(score) == True:
        initials = input("3 letter intials plz: ")
        while initials.isalpha() == False or len(initials) != 3:
            initials = input("3 letter intials plz: ")
        write_leaderboard(score, initials)
        print_leaderboard()




if __name__ == "__main__":
    main()
