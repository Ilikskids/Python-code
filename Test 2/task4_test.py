from task4_dog import Dog  # put your class definition in task4_dog.py
 
def main():
    test_dog = Dog(10, "Kelpie Cross", "Bitza")
    print("id: " + str(test_dog.id))
    print("breed: " + test_dog.breed)
    print("name: " + test_dog.name)

if __name__ == "__main__":
    main()
