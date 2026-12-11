'''
Utility functions for the benchmark
'''
import numpy as np
import sympy as sp
import numbers
import zss
import math

import multiprocessing


def add_noise(X:np.ndarray, y:np.ndarray, noise_level:float, both:bool = False) -> tuple:
    """
    Add noise to the problem.

    Parameters
    ----------
    X : np.ndarray
        The input data
    y : np.ndarray
        The output data
    noise_level : float
        The noise level
    both : bool
        If True, add noise to both X and y otherwise only y
    Returns
    -------
    X : np.ndarray
        The input data with (possible) noise
    y : np.ndarray
        The output data with noise
    noise_level : float
        The noise level used
    """

    # possible alternative:
    # normalize data, add noise, denormalize data
    if both:
        P = np.column_stack([X, y])
        #magnitude = np.sqrt(np.mean(P**2, axis = 0))
        magnitude = np.mean(np.abs(P), axis = 0)	

        noise = np.random.normal(np.zeros(P.shape[1]), noise_level*magnitude, size = P.shape)
        P += noise
        return P[:, :-1], P[:, -1]
    else:
        magnitude = np.sqrt(np.mean(y**2))
        if np.isfinite(magnitude):
            noise = np.random.normal(np.zeros(y.shape), noise_level*magnitude, size = y.shape)
            y += noise
        else:
            noise_level = 0.0
        return X, y, noise_level

def predict(expr:sp.Expr, X:np.ndarray) -> np.ndarray:
    """
    Evaluates expression at datapoints X.

    Params:
        expr... sympy expression
        X... sample matrix (n_samples x n_dim)
    
    Returns:
        predictions as numpy array (n_samples)
    """

    try:
        return eval_expr_numpy(expr, X)
    except Exception as e:
        pass

    # if failed, try to convert to sympy first
    if type(expr) == str:
        expr = sp.sympify(expr)
    try:
        return eval_expr_numpy(expr, X)
    except Exception as e:
        pass

    # last resort: sympy eval
    try:
        return eval_expr(expr, X)
    except Exception as e:
        pass

def expr2numpy(expr:sp.Expr, d:int) -> str:
    """
    Creates a numpy string that can be evaluated using 'eval'.

    Params:
        expr... sympy expression
        d... dimensionality of input

    Returns:
        expression string with numpy operations
    """
    repl_dict = {
        'exp' : 'np.exp',
        '^' : '**',
        'sin' : 'np.sin',
        'cos' : 'np.cos',
        'log' : 'np.log',
        'ln' : 'np.log',
        'asin' : 'np.arcsin',
        'tan' : 'np.tan',
        'cot' : '1/np.tan',
        'atan' : 'np.arctan',
        'sqrt' : 'np.sqrt',
        'pi' : 'np.pi',
        'E' : 'np.e',
        'Abs' : 'np.abs',
    }
    expr_str = str(expr)
    for s in repl_dict:
        expr_str = expr_str.replace(s, repl_dict[s])
    for i in range(d):
        expr_str = expr_str.replace(f'x_{i}', f'X[:, {i}]')
    return expr_str

def eval_expr_numpy(expr:sp.Expr, X:np.ndarray) -> np.ndarray:
    """
    Evaluate an expression using numpy (fast).

    Params:
        expr... expression
        X... data on which to evaluate
    
    Returns:
        y = expr(X) as numpy array
    """
    np_str = expr2numpy(str(expr), X.shape[1])
    y = eval(np_str)
    return y

def eval_expr(expr:sp.Expr, X:np.ndarray) -> np.ndarray:
    """
    Evaluates a sympy expression for the given samples.

    Parameters:
        expr: sympy expression
        X: numpy array of shape (n_samples, n_features), sample points

    Returns:
        numpy array of evaluated values, one for each row in X
    """
    x_symbs = [f'x_{i}' for i in range(X.shape[1])]
    exec_func = sp.lambdify(x_symbs, expr)
    pred = exec_func(*[X[:, i] for i in range(X.shape[1])])
    if isinstance(pred, numbers.Number):
        pred = pred*np.ones(X.shape[0])
    return pred

def queued_func(func, queue:multiprocessing.Queue, args:dict = {}) -> None:
    '''
    Function to be used for multiprocessing.

    @Params:
        func... function to be executed
        queue... multiprocessing queue
        
    @Returns:
        None
    '''

    ret = func(**args)
    queue.put({"result": ret})

def is_const_symbolic(expr:sp.Expr, timeout:float = 2.0) -> bool:
    '''
    Checks whether sympy expression is a constant.

    @Params:
        expr... sympy expression
        timeout... timeout in seconds

    @Returns:
        True, if expression is a constant
    '''

    # timed out check
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=queued_func, args=(expr.is_constant, q))
    p.start()
    p.join(timeout=timeout)
    p.terminate()

    if p.exitcode is None:
        # Process is still alive, indicating a timeout
        return False
    else:
        # Get the result from the queue
        result = q.get(block=False)
        return result["result"]
    
def is_const_symbolic_old(expr:sp.Expr) -> bool:
    '''
    Checks whether sympy expression is a constant.

    @Params:
        expr... sympy expression

    @Returns:
        True, if expression is a constant
    '''

    return expr.is_constant()

def is_const_numeric(expr:sp.Expr, X:np.ndarray, atol:float=1e-8, rtol:float=1e-5) -> bool:
    '''
    Checks whether sympy expression is a constant.

    @Params:
        expr... sympy expression
        X... samples at which we know that expr must evaluate

    @Returns:
        True, if expression is a constant
    '''
    pred = eval_expr(expr, X)

    # If the result is None (due to NaN/inf), treat as non-constant
    if pred is None:
        return False

    # Compare each element of pred to the mean of pred within the tolerance
    mean_pred = np.mean(pred)
    return np.all(np.isclose(pred, mean_pred, atol=atol, rtol=rtol))

def replace_numbers_in_expr_with_placeholders(expr:sp.Expr) -> sp.Expr: 
    """
    Replaces all numbers in the expression with placeholders (c_1, c_2, ...).
    
    Parameters:
        expr: sympy expression
    
    Returns:
        expression with numbers replaced by placeholders
    """
    expr = sp.sympify(expr)  # Ensure the input is a sympy expression
    
    # Function to identify atomic numbers
    is_atomic_number = lambda e: e.is_Atom and e.is_number
    
    # Collect all unique numbers in the expression
    unique_numbers = list({subexpr for subexpr in sp.preorder_traversal(expr) if is_atomic_number(subexpr)})
    
    # Create a mapping from numbers to placeholders
    mapping = {f"c_{i+1}": num for i, num in enumerate(unique_numbers)}
    
    # Create substitution rules
    substitution = {num: sp.Symbol(placeholder) for placeholder, num in mapping.items()}
    
    # Perform the substitution
    modified_expr = expr.subs(substitution)
    
    return modified_expr

def get_alternatives(expr:sp.Expr, timeout:float = 0.1) -> list:
    '''
    Returns alternative formulations of the same expression.
    Params:
        expr... sympy expression

    Returns:
        list of different formulations according to sympy
    '''
    variant_funcs = [sp.expand, sp.factor, sp.cancel, sp.apart, 
                  sp.trigsimp, sp.expand_trig,
                  sp.powsimp, sp.expand_power_exp, sp.expand_power_base, sp.powdenest,
                  sp.expand_log, sp.logcombine]
    seen = [str(expr)]
    res = [expr]
    for func in variant_funcs:

        # timed out check
        q = multiprocessing.Queue()
        p = multiprocessing.Process(target=queued_func, args=(func, q, {"expr": expr}))
        p.start()
        p.join(timeout=timeout/len(variant_funcs))
        p.terminate()

        if p.exitcode is None:
            # Process is still alive, indicating a timeout
            tmp = str(expr)
        else:
            # Get the result from the queue
            result = q.get(block=False)
            tmp = result["result"]
            
        tmp_str = str(tmp)
        if tmp_str not in seen:
            res.append(tmp)
            seen.append(tmp_str)
    return res

def get_alternatives_old(expr:sp.Expr) -> list:
    '''
    Returns alternative formulations of the same expression.
    Params:
        expr... sympy expression

    Returns:
        list of different formulations according to sympy
    '''
    variant_funcs = [sp.expand, sp.factor, sp.cancel, sp.apart, 
                  sp.trigsimp, sp.expand_trig,
                  sp.powsimp, sp.expand_power_exp, sp.expand_power_base, sp.powdenest,
                  sp.expand_log, sp.logcombine]
    seen = [str(expr)]
    res = [expr]
    for func in variant_funcs:
        try:
            tmp = func(expr)
        except NotImplementedError:
            continue
        tmp_str = str(tmp)
        if tmp_str not in seen:
            res.append(tmp)
            seen.append(tmp_str)
    return res

def get_subexprs_sympy(expr:sp.Expr) -> list:
    '''
    Splits an expression into subexpressions.
    
    Params:
        expr... sympy expression

    Returns:
        list of all subexpressions according to sympy
    '''
    if not expr.args:
        return [expr]
    children = expr.args
    subs = [expr]
    for c in children:
        subs += get_subexprs_sympy(c)
    return subs

def expr2tree(expr:sp.Expr) -> zss.Node:
    op = str(expr.func)
    children = expr.args
    if len(children) == 0:
        return zss.Node(op)
    else:
        ret = zss.Node(op)
        for child in children:
            ret.addkid(expr2tree(child))
        return ret

def count_nodes(zss_node:zss.Node) -> int:
    '''
    Counts the number of nodes in a tree.

    Params:
        zss_node... zss node

    Returns:    
        number of nodes in the tree
    '''
    if zss_node is None:
        return 0
    count = 1
    for child in zss_node.children:
        count += count_nodes(child)
    return count

def get_number_complexity(number, use_number_snapping=False, rel_tol=1e-9, abs_tol=1e-10) -> float:
    '''
    Get the complexity of a number in bits. 

    Args:
        number (float): the number to get the complexity for
        use_number_snapping (bool): if True, snap the number to the nearest integer or rational number if the difference is smaller than epsilon.

    Returns:
        bit_complexity (float): 
    '''
    n = float(number)
    
    # check nan
    if np.isnan(n):
        raise ValueError("Number is NaN")

    # Check if close to an integer
    if math.isclose(n, round(n), rel_tol=rel_tol, abs_tol=abs_tol):
        return np.log2(1 + np.float64(abs(int(round(n))))) # IMPORTANT: for some reason np.log2 only works on float64 ... so we have to turn the integer back to float64 to make it work

    # Check if close to a rational approximationy
    if use_number_snapping:
        approx = bestApproximation(n, 10000)
        approx_value = approx[0]
        if approx_value is not None and math.isclose(n, approx_value, rel_tol=rel_tol, abs_tol=abs_tol):
            _, numerator, denominator, _ = approx
            return np.log2((1 + abs(numerator)) * abs(denominator))
    
    # check natural constants
    if math.isclose(n, math.pi, rel_tol=rel_tol, abs_tol=abs_tol):
        return np.log2(1+3)

    #else:
    #    PrecisionFloorLoss = 1e-14
    #    return np.log2(1 + (float(n) / PrecisionFloorLoss) ** 2) / 2

    # otherwise: expect real number of given precision, approximate real number with given procision by scientific notation -> approximate bits roughly by magnitude of number
    # Handle negative numbers
    n = abs(n)

    # Get the base-10 exponent
    exponent = int(math.floor(math.log10(n)))

    # Calculate the mantissa
    mantissa = n / (10 ** exponent)

    # Calculate mantissa bits -> we use an approximation of the magnitude of the number here and discard the fractional precision
    mantissa_bits = np.log2(mantissa)

    # Calculate exponent bits -> we use an approximation of the magnitude here 
    exponent_bits = np.log2(math.pow(10, abs(exponent)))

    # Total bits = mantissa + exponent + sign
    return mantissa_bits + exponent_bits + 1  # Add 1 for the sign bit

################################################################
# The following code is taken from AIFeynman
# https://github.com/SJ001/AI-Feynman/blob/master/aifeynman/S_snap.py
def bestApproximation(x:float, imax:int):
    """
    AI FEYNMAN based description length computations. 
    https://github.com/SJ001/AI-Feynman/blob/master/aifeynman/S_snap.py
    """
    # The input is a numpy parameter vector p.
    # The output is an integer specifying which parameter to change,
    # and a float specifying the new value.
    def float2contfrac(x,nmax):
        x = float(x)
        c = [np.floor(x)]
        y = x - np.floor(x)
        k = 0
        while np.abs(y)!=0 and k<nmax:
            y = 1 / float(y)
            i = np.floor(y)
            c.append(i)
            y = y - i
            k = k + 1
        return c
    
    def contfrac2frac(seq):
        ''' Convert the simple continued fraction in `seq`
            into a fraction, num / den
            '''
        num, den = 1, 0
        for u in reversed(seq):
            num, den = den + num*u, num
        return num, den
    
    def contFracRationalApproximations(c):
        return np.array(list(contfrac2frac(c[:i+1]) for i in range(len(c))))
    
    def contFracApproximations(c):
        q = contFracRationalApproximations(c)
        return q[:,0] / float(q[:,1])
    
    def truncateContFrac(q,imax):
        k = 0
        while k < len(q) and np.maximum(np.abs(q[k,0]), q[k,1]) <= imax:
            k = k + 1
        return q[:k]
    
    def pval(p):
        p = p.astype(float)
        return 1 - np.exp(-p ** 0.87 / 0.36)
    
    xsign = np.sign(x)
    q = truncateContFrac(contFracRationalApproximations(float2contfrac(abs(x),20)),imax)
    
    if len(q) > 0:
        p = np.abs(q[:,0] / q[:,1] - abs(x)).astype(float) * (1 + np.abs(q[:,0])) * q[:,1]
        p = pval(p)
        i = np.argmin(p)
        return (xsign * q[i,0] / float(q[i,1]), xsign* q[i,0], q[i,1], p[i])
    else:
        return (None, 0, 0, 1)

def integerSnap(p, top=1):
    p = np.array(p)
    metric = np.abs(p - np.round(p.astype(np.double)))
    chosen = np.argsort(metric)[:top]
    return dict(list(zip(chosen, np.round(p.astype(np.double))[chosen])))

def zeroSnap(p, top=1):
    p = np.array(p)
    metric = np.abs(p)
    chosen = np.argsort(metric)[:top]
    return dict(list(zip(chosen, np.zeros(len(chosen)))))

def rationalSnap(p, top=1):
    """Snap to nearest rational number using continued fraction."""
    p = np.array(p)
    snaps = np.array(list(bestApproximation(x,10) for x in p))
    chosen = np.argsort(snaps[:, 3])[:top]    
    d = dict(list(zip(chosen, snaps[chosen, 1:3])))
    d = {k:  f"{val[0]}/{val[1]}" for k,val in d.items()}
    
    return d

################################################################
