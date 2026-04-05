def calculate_word_values(word):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    
    # Convert to lowercase
    word = word.lower()
    total = 0 

    # Calculate total
    for letter in word:
        if letter in alphabet:
            total += alphabet.index(letter) + 1

    # Reduce to single digit
    def to_single_digit(num):
        while num > 9:
            total_sum = 0 
            for digit in str(num):
                total_sum += int(digit)
            num = total_sum
        return num

    single_digit_value = to_single_digit(total)

    # Instead of printing, we RETURN the values back to the web app
    return total, single_digit_value