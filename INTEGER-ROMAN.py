class IntegerToRoman:
    def __init__(self, number):
        self.__number = number
        self.numeral_symbol = [
            ("M", 1000), ("CM", 900), ("D", 500), ("CD", 400),
            ("C", 100), ("XC", 90), ("L", 50), ("XL", 40),
            ("X", 10), ("IX", 9), ("V", 5), ("IV", 4), ("I", 1)
        ]

    def __convert(self):
        num = self.__number
        roman = ""
        for symbol, value in self.numeral_symbol:
            while num >= value:
                roman += symbol
                num -= value
        return roman

    def get_roman(self):
        return self.__convert()


if __name__ == "__main__":
    n = int(input("Enter an integer: "))
    converter = IntegerToRoman(n)
    result = converter.get_roman()
    print("Roman Numeral:", result)

