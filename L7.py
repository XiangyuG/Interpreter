# TODO 1: main DONE
# TODO 2: Token DONE
# TODO 3: Lexer DONE
# TODO 4: Parser
    # AST
    # BinOp, Num
# TODO 5: visit

INTEGER, PLUS, MINUS, MULTI, DIV, LPAREN, RPAREN, EOF = \
'INTEGER', 'PLUS', 'MINUS', 'MULTI', 'DIV', '(', ')', 'EOF'

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    def __str__(self):
        return f"self.type={self.type}, self.value={self.value}"

class Lexer:
    def __init__(self, form):
        self.form = form
        self.pos = 0
        self.curr_char = self.form[self.pos]
        print("Enter lexer")

    def error(self):
        print(f"self.curr_char = {self.curr_char}")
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
            if self.curr_char == '(':
                self.advance()
                return Token(LPAREN, '(')
            if self.curr_char == ')':
                self.advance()
                return Token(RPAREN, ')')
            self.error()
        return Token(EOF, None)
        

class AST:
    pass

class BinOp(AST):
    def __init__(self, op, left, right):
        self.token = self.op = op
        self.left = left
        self.right = right

class Num(AST):
    def __init__(self, token):
        self.token = token
        self.value = self.token.value

class Parser:
    def __init__(self, lexer):
        print("Enter parser initialization")
        self.lexer = lexer
        print("before get_next_token")
        self.curr_token = self.lexer.get_next_token()
        print("after get_next_token")

    def error(self):
        raise Exception('Parser error')

    def eat(self, type):
        if self.curr_token.type == type:
            self.curr_token = self.lexer.get_next_token()
        else:
            self.error()

    def factor(self):
        if self.curr_token.type == INTEGER:
            result = self.curr_token
            self.eat(INTEGER)
            return Num(result)
        elif self.curr_token.type == LPAREN:
            self.eat(LPAREN)
            node = self.expr()
            self.eat(RPAREN)
            return node

    def term(self):
        node = self.factor()
        while self.curr_token.type in (MULTI, DIV):
            token = self.curr_token
            if token.type == MULTI:
                self.eat(MULTI)
            elif token.type == DIV:
                self.eat(DIV)
            node = BinOp(op=token, left=node, right=self.factor())
        return node

    def expr(self):
        print("Enter expr")
        node = self.term()
        while self.curr_token.type in (PLUS, MINUS):
            print("Come expr")
            token = self.curr_token
            if token.type == PLUS:
                self.eat(PLUS)
            elif token.type == MINUS:
                self.eat(MINUS)
            node = BinOp(op=token, left=node, right=self.term())
        return node

    def parse(self):
        return self.expr()

class NodeVisitor:
    def visit(self, node):
        method_name = 'visit_' + type(node).__name__
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception(f'no visit_{type(node).__name__} function')

class Interpreter(NodeVisitor):
    def __init__(self, parser):
        self.parser = parser

    def visit_Num(self, node):
        return node.value

    def visit_BinOp(self, node):
        if node.op.type == PLUS:
            return self.visit(node.left) + self.visit(node.right)
        elif node.op.type == MINUS:
            return self.visit(node.left) - self.visit(node.right)
        elif node.op.type == MULTI:
            return self.visit(node.left) * self.visit(node.right)
        elif node.op.type == DIV:
            return self.visit(node.left) / self.visit(node.right)

    def interpret(self):
        tree = self.parser.expr()
        return self.visit(tree)

def main():
    while 1:
        try:
            form = input('calc>')
        except EOFError:
            break
        if form is None:
            continue
        lexer = Lexer(form)
        print("after lexer")
        parser = Parser(lexer)
        interpreter = Interpreter(parser)
        result = interpreter.interpret()
        print(f"final output is {result}")

if __name__ == '__main__':
    main()

