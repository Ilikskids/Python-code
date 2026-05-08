def main():
    total = 0

    for i in range(1, 11):
        user_input = int(input("Enter an integer "+ str(i) +": "))
        total += user_input

    print("Total is:", total)

if __name__ == "__main__":
    main()