import time

def helpful_function():
    print("This is a helpful function that does something useful.")

def stupid_function():
    print("This is a stupid function that takes a long time to run.")
    for i in range(8):
        time.sleep(1)
        print(f"Stupid function is running... {i+1}/8")

def main():
    print("Starting the main function...")
    helpful_function()
    stupid_function()
    print("Main function has completed.")

if __name__ == "__main__":
    main() # this will NOT run at import time!