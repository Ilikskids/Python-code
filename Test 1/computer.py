import input_functions

# Complete the code below
# Use input_functions to read the data from the user

# Create a Python class that can be used to create records for the computer
# A computer has: an id (integer), a manufacturer (string), a model (string), and a price (float)
class Computer:
    def __init__(self, id, manufacturer, model, price):
        self.id = id
        self.manufacturer = manufacturer
        self.model = model
        self.price = price
         


# A function that reads from the terminal values for each of the fields in a computer record and returns the completed record
def read_a_computer():
    id = input_functions.read_integer('Enter computer id:')
    manufacturer = input_functions.read_string('Enter manufacturer:')
    model = input_functions.read_string('Enter model:')
    price = input_functions.read_float('Enter price:')
    return Computer(id, manufacturer, model, price)




# A function that calls your read_a_computer() and returns an array of computers
def read_computers():
    array = []
    count = input_functions.read_integer("How many computers are you entering: ")
    for i in range(count):
        array.append(read_a_computer())
    return array

# A procedure that takes a computer record and writes each of the fields to the terminal
def print_a_computer(computer):
    print('Id: %d' % computer.id)
    print('Manufacturer: %s' % computer.manufacturer)
    print('Model: %s' % computer.model)
    print('Price: %.2f\n' % computer.price)


# A procedure that calls your print_a_computer(computer) procedure for each computer in the array
def print_computers(computers):
    for computer in computers:
         print_a_computer(computer)

def main():
	computers = read_computers()
	print_computers(computers)

main()