
def isNumber(s: str) -> bool:
    num = False
    exp = False
    dot = False

    for i, c in enumerate(s):

        if c.isdigit():
            num = True

        elif c == '+' or c == '-':
            if i != 0 and s[i - 1] not in ('e', 'E'):
                return False

            num = False

        elif c == '.':
            if dot or exp:
                return False

            dot = True

        elif c == 'e' or c == 'E':
            if exp or not num:
                return False

            exp = True
            num = False

        else:
            return False

    return num


def main():
    s = input("Enter a number: ")

    if isNumber(s):
        print("Valid Number")
    else:
        print("Invalid Number")


if __name__ == "__main__":
    main()
