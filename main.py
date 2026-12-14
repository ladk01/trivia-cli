
from question import clean_input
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
    key = clean_input()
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
