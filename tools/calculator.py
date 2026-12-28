
import ast
import operator


# Supported mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluate_expression(node):
    """Safely evaluate supported mathematical expressions."""

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numeric values are allowed.")

    if isinstance(node, ast.BinOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported mathematical operation.")

        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent is too large.")

        return operation(left, right)

    if isinstance(node, ast.UnaryOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported unary operation.")

        return operation(evaluate_expression(node.operand))

    raise ValueError("Invalid mathematical expression.")


def calculate(expression: str) -> dict:
    """Calculate a mathematical expression safely."""

    try:
        if not expression or len(expression) > 200:
            raise ValueError("Expression is empty or too long.")

        parsed_expression = ast.parse(
            expression,
            mode="eval"
        )

        result = evaluate_expression(parsed_expression.body)

        if isinstance(result, complex):
            raise ValueError("Complex results are not supported.")

        return {
            "expression": expression,
            "result": result,
            "success": True
        }

    except Exception as error:
        return {
            "expression": expression,
            "error": str(error),
            "success": False
        }


if __name__ == "__main__":
    test_expression = "250 * 4 + 150"

    print("Calculator Tool Test")
    print("--------------------")

    result = calculate(test_expression)

    print("Expression:", result["expression"])
    print("Result:", result.get("result", result.get("error")))
    print("Success:", result["success"])
