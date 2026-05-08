import input_functions as input_functions
def get_letter_label():
    user_input_title = input_functions.read_string("Please enter your title (Mr, Mrs, Ms, Miss, Dr): ")
    user_input_firstname = input_functions.read_string("Please enter your first name: ")
    user_input_lastname = input_functions.read_string("Please enter your last name: ")
    user_input_house_or_unit_number = input_functions.read_string("Please enter the house or unit number:")
    user_input_street_name = input_functions.read_string("Please enter the street name: ")
    user_input_suburb = input_functions.read_string("Please enter the suburb: ")
    user_input_postcode = input_functions.read_integer_in_range("Please enter a postcode (0000 - 9999):", 9999, 0)
    line1=f"{user_input_title} {user_input_firstname} {user_input_lastname}"
    line2=f"{user_input_house_or_unit_number} {user_input_street_name}"
    line3=f"{user_input_suburb} {user_input_postcode}"
    return f"{line1}\n {line2}\n {line3}"

def return_letter_message():
    user_input_subject_line = input_functions.read_string("Please enter your message subject line:")
    user_input_message_content = input_functions.read_string("Please enter your message content:")
    return f"RE: {user_input_subject_line}\n\n{user_input_message_content}"


def print_letter(label, message):
    print("\n" + label)
    print()
    print(message)



def main():
    label = get_letter_label()
    message = return_letter_message()
    print_letter(label, message)





if __name__ == "__main__":
    main()