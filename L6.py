INTEGER, PLUS, MINUS, MULTI, DIV, LPAREN, RPAREN, EOF = \
    'INTEGER', 'PLUS', 'MINUS', 'MULTI', 'DIV', '(', ')', 'EOF'
# TODO: define Token
class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    def __str__(self):
        return f'self.type={self.type}, self.value={self.value}'

# TODO: define Lexer
class Lexer:
    def __init__(self, form):
        self.form = form
        self.pos = 0
        self.curr_char = self.form[self.pos]

    def error(self):
        raise Exception('Lexer error')

    def advance(self):
        self.pos += 1
        if self.pos > len(self.form) - 1:
            self.curr_char = None
        else:
            self.curr_char = self.form[self.pos]

    def skip_space(self):
        while self.curr_char is not None and self.curr_char.isspace():
            self.advance()

    def integer(self):
        ret_str = ''
        while self.curr_char is not None and self.curr_char.isdigit():
            ret_str += self.curr_char
            self.advance()
        return int(ret_str)

    def get_next_token(self):
        while self.curr_char is not None:
            if self.curr_char.isdigit():
                return Token(INTEGER, self.integer())
            if self.curr_char.isspace():
                self.skip_space()
                continue
            if self.curr_char == '(':
                self.advance()
                return Token(LPAREN, '(')
            if self.curr_char == ')':
                self.advance()
                return Token(RPAREN, ')')
            if self.curr_char == '+':
                self.advance()
                return Token(PLUS, '+')
            if self.curr_char == '-':
                self.advance()
                return Token(MINUS, '-')
            if self.curr_char == '*':
                self.advance()
                return Token(MULTI, '*')
            if self.curr_char == '/':
                self.advance()
                return Token(DIV, '/')
            self.error()
        return Token(EOF, None)


# TODO: define Interpreter
class Interpreter:
    def __init__(self, lexer):
        self.lexer = lexer
        self.curr_token = self.lexer.get_next_token()
    
    def error(self):
        raise Exception('Interpreter error')

    def eat(self, type):
        if self.curr_token.type == type:
            self.curr_token = self.lexer.get_next_token()
        else:
            self.error()

    def factor(self):
        if self.curr_token.type == LPAREN:
            self.eat(LPAREN)
            result = self.expr()
            self.eat(RPAREN)
            return result
        elif self.curr_token.type == INTEGER:
            result = self.curr_token.value
            self.eat(INTEGER)
            return result
        else:
            self.error()

    def term(self):
        result = self.factor()
        while self.curr_token.type in (MULTI, DIV):
            if self.curr_token.type == MULTI:
                self.eat(MULTI)
                result *= self.factor()
            elif self.curr_token.type == DIV:
                self.eat(DIV)
                result /= self.factor()
        return result

    def expr(self):
        result = self.term()
        while self.curr_token.type in (PLUS, MINUS):
            if self.curr_token.type == PLUS:
                self.eat(PLUS)
                result += self.term()
            elif self.curr_token.type == MINUS:
                self.eat(MINUS)
                result -= self.term()

        return result

# TODO: main function DONE
def main():
    while 1:
        try:
            form = input('calc> ')
        except EOFError:
            break
        if not form:
            continue
        lexer = Lexer(form)
        interpreter = Interpreter(lexer)
        res = interpreter.expr()
        print(f"final output value is {res}")
if __name__ == '__main__':
    main()