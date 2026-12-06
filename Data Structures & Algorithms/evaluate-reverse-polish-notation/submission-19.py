class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = ["+", "-", "*", "/"]
        for token in tokens:
            if token not in operations:
                stack.append(int(token))
            elif token.isnumeric() == False:
                num2 = stack.pop()
                num1 = stack.pop()
                if token == "+":
                    result = num1 + num2
                    stack.append(result)
                elif token == "-":
                    result = num1 - num2
                    stack.append(result)
                elif token == "*":
                    result = num1 * num2
                    stack.append(result)
                elif token == "/":
                    result = num1 / num2
                    stack.append(int(result))
        return int(stack[0])
            