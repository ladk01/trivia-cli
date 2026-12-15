
from question import clean_input, print_categories, url_cons
import question
from urllib.request import urlopen
from urllib.error import URLError


def print_banner():
    banner = r"""
===========================================================================
 ████████╗██████╗ ██╗██╗   ██╗██╗ █████╗      ██████╗██╗     ██╗
 ╚══██╔══╝██╔══██╗██║██║   ██║██║██╔══██╗    ██╔════╝██║     ██║
    ██║   ██████╔╝██║██║   ██║██║███████║    ██║     ██║     ██║
    ██║   ██╔══██╗██║╚██╗ ██╔╝██║██╔══██║    ██║     ██║     ██║
    ██║   ██║  ██║██║ ╚████╔╝ ██║██║  ██║    ╚██████╗███████╗██║
    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝  ╚═╝╚═╝  ╚═╝     ╚═════╝╚══════╝╚═╝
===========================================================================
"""
    print(banner)

def main():
    print_banner()
    print_categories()
    cat = input("Select Category using number: ")

    while cat.isdigit() == False or int(cat) not in range(9,34):
        print_categories()
        cat = input("Category?: ")

    amount = input("amount of questions?: ")
    while amount.isdigit() == False or int(amount) not in range (1,51):
        amount = input("amount of questions?: ")
    try:
        key = clean_input(url_cons(amount, int(cat)))
    except URLError:
        print("couldnt reach the trivia server, check your internet connection and try again.")
        return
    except Exception as e:
        print(e)
        return


    score = 0
    print()
    for ques in key:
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














if __name__ == "__main__":
    main()
