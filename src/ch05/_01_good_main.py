# python ./src/ch05/_01_good_main.py
import good_utils # this won't run at import time because of the if __name__ == "__main__" guard in good_utils.py

def main():
    good_utils.helpful_function()
    
if __name__ == "__main__":
    main()