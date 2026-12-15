
from question import clean_input, print_categories, url_cons
import question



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
    while cat.isdigit() == False or int(cat) not in range(9,33):
        print_categories()
        cat = input("Category?: ")

    amount = input("amount of questions?: ")
    key = clean_input(url_cons(amount, cat))
    score = 0
    for ques in key:
        ques.display()
        player = input("what is your answer?: ")
        while player not in ["1","2","3","4"]:
            ques.display()
            player = input("what is your answer?: ")
        if ques.checkans(int(player)):
            print("correct!")
            print()
            score += 50
        else:
            print("incorrect")
            print()
    print(f"FINAL SCORE: {score}")














if __name__ == "__main__":
    main()
