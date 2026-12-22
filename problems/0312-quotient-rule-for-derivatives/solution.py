import torch
def dvt(coeffs:list,x,h = 1e-5):
    return (function(coeffs,x+h) - function(coeffs,x))/h

def function(coeffs:list,x:int):
    n = len(coeffs)-1
    res = 0
    for a in coeffs:
        res += a * pow(x,n)
        n -= 1
    return res


def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> torch.Tensor:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x) as a scalar torch.Tensor
    """
    # Your code here
    return torch.tensor((dvt(g_coeffs,x) * function(h_coeffs,x) - function(g_coeffs,x) * dvt(h_coeffs,x))/pow(function(h_coeffs,x),2))