

 # Exercise 1: The Palindrome Challenge


   1. # Write pseudocode for a function that checks if a string is a palindrome.

  # pseudocode in a narrative form

   Palindrome Check, Imagine someone gives you a word, like madam, or a number, like 121. 
   Keep the original safe. Write it down exactly as it was given. Make a backwards version.
    Read the word or number from the end back to the beginning. For madam, reading backwards gives madam.
     For 121, reading backwards gives 121. For hello, reading backwards gives olleh. Compare the two versions. 
     If the original and the backwards version are the same, then it’s a palindrome. 
     If they are different, then it’s not a palindrome. Say the result. 
     Example: madam “The value entered is a palindrome.” Example: hello “The value entered is not a palindrome.” 

# Formal, structured, and easy to implement in any programming language.
   FUNCTION check_palindrome(string)
    SET original = string
    SET reversed_string = reverse(original)

    IF original = reversed_string THEN
        PRINT "The value entered is a palindrome."
    ELSE
        PRINT "The value entered is not a palindrome."
    ENDIF
END FUNCTION

START
    PROMPT user to "Enter a word or number"
    READ user_input
    CALL check_palindrome(user_input)
END

      
 2.  # Implement your solution in Python.

def check_palindrome(string):
    # Store the original string
    original = string

    # Reverse the string using slicing
    reversed_string = original[::-1]

    # Compare the original and reversed strings
    if original == reversed_string:
        print("The value entered is a palindrome.")
    else:
        print("The value entered is not a palindrome.")

# Prompt the user for input
user_input = input("Enter a word or number: ")

# Call the function with the user input
check_palindrome(user_input)


step 2.Use AI to learn

# Time Complexity

    Reversing the string (string[::-1]) takes O(n) time, where n is the length of the string.

    Comparing the original and reversed strings also takes O(n).

    Overall complexity: O(n) time and O(n) space (because slicing creates a new copy).

    This is fine for small inputs, but for very large strings, the extra memory use can matter.

# Edge Cases You Might Miss


    Empty string ("") → usually considered a palindrome.

    Single character ("a") → always a palindrome.

    Mixed case ("RaceCar") → your function will say not a palindrome unless you normalize case.

    Spaces and punctuation ("A man a plan a canal Panama") → fails unless you strip spaces/punctuation.

    Unicode characters or accented letters ("réer") → may fail depending on normalization.

    Numbers with formatting ("010") → technically a palindrome, but may be confusing.

# Better Approaches

    Two‑Pointer Technique (Space‑Efficient)

        Compare characters from both ends moving inward.

        Stops early if mismatch is found.

        Time complexity: O(n), space complexity: O(1).
    

    def is_palindrome(s):
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    This avoids creating a reversed copy.

# Normalization for Real‑World Inputs

        Convert to lowercase (s.lower()).

        Remove spaces/punctuation (re.sub(r'[^a-z0-9]', '', s.lower())).

        Ensures phrases and mixed‑case words are handled correctly.

# Summary

    Your current slicing approach is simple and beginner‑friendly.

    For efficiency, the two‑pointer method is better.

    For robustness, add normalization to handle case, spaces, punctuation, and Unicode.

    Edge cases like empty strings, single characters, and formatted inputs should be considered.


# step 3. Reflection 

 # What did you learn from solving it before asking AI?

    I learnt so many approach to solve problems when my code is not giving me desire results.

# How is your understanding different now?
       My understaning is different now because: 
       I  have more confidence in myself and i get enligthen the more whenever i solve a particular challenge 
        myself.

       
 # Could you now write similar functions (e.g., reverse a string) without help?
      yes, i can write similer function, but still use AI for deeper understanding


def reverse_string(string):
    reversed_str = string[::-1]   # slicing trick
    return reversed_str

user_input = input("Enter a word: ")
result = reverse_string(user_input)
print("Reversed string is:", result)
