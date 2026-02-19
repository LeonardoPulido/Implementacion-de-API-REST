import ast
import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


class CalculatorError(Exception):
    pass


def _safe_eval_expression(expression: str) -> float:
    expression = (expression or '').strip()
    if not expression:
        raise CalculatorError('expression is required')

    try:
        tree = ast.parse(expression, mode='eval')
    except SyntaxError as exc:
        raise CalculatorError('invalid expression') from exc

    allowed_bin_ops = (ast.Add, ast.Sub, ast.Mult, ast.Div)
    allowed_unary_ops = (ast.UAdd, ast.USub)

    def _eval(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return _eval(node.body)

        if isinstance(node, ast.BinOp) and isinstance(node.op, allowed_bin_ops):
            left = _eval(node.left)
            right = _eval(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                if right == 0:
                    raise CalculatorError('division by zero')
                return left / right

        if isinstance(node, ast.UnaryOp) and isinstance(node.op, allowed_unary_ops):
            value = _eval(node.operand)
            if isinstance(node.op, ast.UAdd):
                return +value
            if isinstance(node.op, ast.USub):
                return -value

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)

        raise CalculatorError('invalid expression')

    return _eval(tree)


@csrf_exempt
def calculate(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'method not allowed'}, status=405)

    try:
        payload = json.loads((request.body or b'{}').decode('utf-8'))
    except json.JSONDecodeError:
        return JsonResponse({'error': 'invalid json'}, status=400)

    expression = payload.get('expression')

    try:
        result = _safe_eval_expression(expression)
    except CalculatorError as exc:
        return JsonResponse({'error': str(exc)}, status=400)

    if result.is_integer():
        return JsonResponse({'result': int(result)})

    return JsonResponse({'result': result})
