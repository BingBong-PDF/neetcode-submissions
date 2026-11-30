import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'+': operator.add , '-': operator.sub , '*': operator.mul , '/': operator.truediv}

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                x = int(stack.pop())
                y = int(stack.pop())
                stack.append(int(operators[token](y,x)))
        
        return stack[0]

