def longest_word_ending_with_al(filename):
    """
    searches for the longest word that ends with "al"
    """

    try:
        file = open(filename)
        content = file.read()
        file.close()

        words = content.lower().split()

        longest_word = ""

        for word in words:
            # Remove punctuation by checking against known punctuation
            clean_word = ""
            punctuation = ".,!?;:\"-'()"

            for char in word:
                if char not in punctuation:
                    clean_word += char

            if clean_word.endswith("al"): #checks for the longest word ending in al
                if len(clean_word) > len(longest_word):
                    longest_word = clean_word

        return longest_word

    except FileNotFoundError: #Runs if the file is not found
        print(f"Error: File '{filename}' not found.")
        return ""

result = longest_word_ending_with_al("book.html")
print(f"Longest word ending with 'al': {result}")