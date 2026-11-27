def is_digit (c) :
    return "0" <= c <="9"

def is_integer(word):
    state =0
    for c in word:
        if state ==0:
            if is_digit(c):
                state =1
            else:
                return False
        elif state ==1:
            if is_digit(c):
                state = 1
            else:
                return False
    return state == 1

def is_real (word):
    state = 0
    for c in word:
        if state == 0:
            if is_digit(c):
              state =1
            else:
                return False
        elif state ==1:
            if is_digit(c):
                state =1
            elif c ==".":
              state +=1
            else:
               return False
        elif state ==2:
            if is_digit(c):
                state +=1
            else:
                return False
        elif state ==3:
            if is_digit(c):
                state = 3
            else:
                return False
    return state == 3

def is_relational(word):
    state = 0
    for c in word:
        if state == 0:
            if c in "<>":
                state=1
            elif c in "!=":
                state = 2
            else:
                return False
        elif state ==1:
            if c =="=":
                state =3
            else: return False
        elif state ==2:
            if c ==("="):
                state = 3
            else :
                return False
        else :
            return False
    return state in (1,3)

def is_assignment(word):
    return word =="="

def is_addition (word):
    return word =="+"

def is_separator(word):
    return len(word)==1 and word in ";,(){}"

def is_letter (c):
    return ("a"<= c<="z") or ("A"<=c<="Z")

def is_identifier(word):
    if word =="":
        return False
    if not(is_letter(word[0]) or word[0]=="_"):
        return False
    for c in word[1:]:
        if not (is_letter(c) or is_digit(c) or c=="_"):
         return False
    return True

KEYWORDS = {"if","else","while","int","float"}

def classify (word):
    if word in KEYWORDS:
        return "KEYWORD"
    if is_identifier(word):
        return "IDENTIFIER"
    if is_integer(word):
        return "INTEGER"
    if is_real(word):
        return "REAL_NUM"
    if is_relational(word):
        return "RELATIONAL_OP"
    if is_assignment(word):
        return "ASSIGNMENT"
    if is_addition(word):
        return "ADDITION_OP"
    if is_separator(word):
        return "SEPARATOR"
    return "INVALID"

def tokensize(text):
    tokens = []
    errors = []
    i = 0
    line = 1
    line_start = 0
    while i < len(text):
        if text[i] == "\n":
            line += 1
            line_start =i+1    # the character after the newline
            i += 1
            continue
        if text[i] in " \t":
            i += 1
            continue
        column = i - line_start + 1
        found = False
        for j in range(len(text), i, -1):
            piece = text[i:j]
            kind = classify(piece)
            if kind != "INVALID":
                if kind in ("INTEGER","REAL_NUM") and j <len(text) and (is_letter(text[j]) or text[j]=="_"):
                    k = j
                    while k < len(text) and (is_letter(text[k]) or is_digit(text[k]) or text[k]=="_"):
                        k += 1
                    errors.append((text[i:k], line,column))
                    i=k
                    found = True
                    break

                tokens.append((kind, piece, line, column))
                i = j
                found = True
                break
        if not found:
            errors.append((text[i], line, column))
            i += 1
    return tokens, errors

def main():
    print("Please write or paste your code. Type end on a new line to finish")
    lines =[]
    while True:
        row = input()
        if row.strip().lower()=="end":
            break
        lines.append(row)
    text = "\n".join(lines)

    tokens , errors = tokensize(text)
    print("\n Tokens:")
    print(f"{'Line':<6}{'Column':<6}{'Type':<16}Lexeme")
    for kind , piece, line , column in tokens:
        print(f"{line:<6}{column:<6}{kind:<16}{piece}")


    print("\n Errors:")
    if errors :
        for text_error, line, column in errors:
            print(f"Lexical error: {text_error!r} at line {line}, column {column}")
    else:
        print("No lexical errors.")

if __name__=="__main__":
    main()









