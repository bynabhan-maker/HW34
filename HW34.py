class RomanConverter:
    def int_to_roman(self, num):
        # 1. Create lists of the numbers and their matching symbols
        numbers = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        result = ""

        for i in range(len(numbers)):
            while num >= numbers[i]:
                result += symbols[i]
                num -= numbers[i] 
                
        return result

converter = RomanConverter()
user_input = int(input("Enter a number: "))
print("Roman Numeral:", converter.int_to_roman(user_input))