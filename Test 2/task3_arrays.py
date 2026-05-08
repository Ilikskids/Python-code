def read_array():
    count = int(input("How many lines are you entering? "))
    lines = []    
    for i in range(count):
        user_input = input("Enter text: ")
        lines.append(user_input)
    return lines

def print_array(a):
    print("Printing lines:")
    for i in range(len(a)):
        print(i, a[i])


def main():
    array = read_array()
    print_array(array)


if __name__ == "__main__":
    main()