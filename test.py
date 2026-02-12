def check_palindrome(string):

    original = string


    reversed_string = original[::-1]

    if original == reversed_string:
        
        print("The value entered is a palindrome.")
    else:
        print("The value entered is not a palindrome.")

user_input = input("Enter a word or number: ")
check_palindrome(user_input)

