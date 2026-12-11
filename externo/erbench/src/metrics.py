'''
Evaluation metrics used for the benchmark
'''
import numpy as np
import utils
import sympy as sp
import zss

from sklearn.metrics import r2_score

def create_metrics_dict() -> dict:
    # create metrics dict value = tuple of worst value and evaluation function
    symbolic_metrics = {
        'recovery' : lambda X, y, expr_true, expr_est, pred: recovery(expr_true, expr_est, X),
        'jaccard' : lambda X, y, expr_true, expr_est, pred: jaccard_index(expr_true, expr_est),
        'ted' : lambda X, y, expr_true, expr_est, pred: tree_edit_distance(expr_true, expr_est),
    }
    numeric_metrics = {
        'r2' : lambda X, y, expr_true, expr_est, pred: r_squared_score(y, pred),
        'r2+' : lambda X, y, expr_true, expr_est, pred: r_squared_plus_score(y, pred),
        'mae' : lambda X, y, expr_true, expr_est, pred: mean_absolute_error(y, pred),
        'mse' : lambda X, y, expr_true, expr_est, pred: mean_squared_error(y, pred),
        'nmse' : lambda X, y, expr_true, expr_est, pred: normalized_mean_squared_error(y, pred),
        'rmse' : lambda X, y, expr_true, expr_est, pred: root_mean_squared_error(y, pred),
        'nrmse' : lambda X, y, expr_true, expr_est, pred: normalized_root_mean_squared_error(y, pred),
        'medl' : lambda X, y, expr_true, expr_est, pred: mean_error_description_length(y, pred),
    }
    complexity_metrics = {
        'treeops' : lambda X, y, expr_true, expr_est, pred: expr_tree_ops(expr_est),
        'treebits' : lambda X, y, expr_true, expr_est, pred: expr_tree_bits(expr_est),
        'treesize' : lambda X, y, expr_true, expr_est, pred: expr_tree_size(expr_est),
    }
    tradeoff_metrics = {
        'paretobits' : lambda X, y, expr_true, expr_est, pred: pareto_score(y, pred, expr_est),
    }
    eval_metrics = {
        'symbolic' : symbolic_metrics,
        'numeric' : numeric_metrics,
        'complexity' : complexity_metrics,
        'tradeoff' : tradeoff_metrics,
    }
    return eval_metrics


####################################################################################################
# Symbolic Evaluation metrics
####################################################################################################

def recovery(expr_true:sp.Expr, expr_est:sp.Expr, X:np.ndarray, symbolic:bool = True) -> bool:
    '''
    Checks symbolic equivalence of expressions.

    Params:
        expr_est... sympy expression
        expr_true... sympy expression
        X... samples at which we know that expr must evaluate
        symbolic... whether to check symbolic equivalence or numerical equivalence
    
    Returns:
        True if both expressions are equivalent.
    
    '''
    if symbolic:
        const_func = utils.is_const_symbolic
    else:
        const_func = lambda expr: utils.is_const_numeric(expr, X)

    # 1. difference reduces to constant
    expr_diff = expr_true - expr_est
    if const_func(expr_diff):
        return True
    else:
        # 2. ratio reduces to constant which is not 0
        expr_ratio = expr_true/expr_est
        if (expr_ratio != 0) and const_func(expr_ratio):
            return True
        else:
            return False

def jaccard_index(expr_true:sp.Expr, expr_est:sp.Expr) -> float:
    '''
    Calculates the jaccard index of two sympy expressions.

    Params:
        expr_true... sympy expression
        expr_est... sympy expression

    Returns:
        Jaccard index of the two expressions
    '''
    tmp_expr1 = utils.replace_numbers_in_expr_with_placeholders(expr_true)
    tmp_expr2 = utils.replace_numbers_in_expr_with_placeholders(expr_est)
    alt1 = utils.get_alternatives(tmp_expr1)
    alt2 = utils.get_alternatives(tmp_expr2)
    M1 = [set([str(subexpr) for subexpr in utils.get_subexprs_sympy(tmp_expr1)]) for tmp_expr1 in alt1]
    M2 = [set([str(subexpr) for subexpr in utils.get_subexprs_sympy(tmp_expr2)]) for tmp_expr2 in alt2]
    return max([len(S1&S2)/len(S1|S2) for S1 in M1 for S2 in M2])

def tree_edit_distance(expr_true:sp.Expr, expr_est:sp.Expr, normalize:bool = False) -> float:
    '''
    Computes the distance between two equation trees.

    Params:
        expr_true... sympy expression
        expr_est... sympy expression
        normalize... whether to normalize the distance by the number of nodes in the ground truth expression
    
    Returns:
        (normalized) tree-edit-distance between the two expressions
    '''

    tree1 = utils.expr2tree(expr_true)
    tree2 = utils.expr2tree(expr_est)
    edit_dist = zss.simple_distance(tree1, tree2)
    if not normalize:
        return edit_dist

    num_gt_nodes = utils.count_nodes(tree1)
    return min([edit_dist, num_gt_nodes]) / num_gt_nodes

####################################################################################################
# Numerical Evaluation metrics
####################################################################################################

def r_squared_score(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates coefficient of determination between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        R2 Score in (-inf, 1)
    '''
    if np.any(np.isnan(pred)):
        return -np.inf

    return r2_score(y, pred)

def r_squared_plus_score(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates positive coefficient of determination between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        R2+ Score in (0, 1)
    '''
    return max(0, r_squared_score(y, pred))

def mean_absolute_error(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates mean absolute error between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        MAE in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    return np.mean(np.abs(y - pred))

def mean_squared_error(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates mean squared error between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        MSE in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    return np.mean((y - pred)**2)

def normalized_mean_squared_error(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates normalized mean squared error between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        NMSE in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    var_y = np.var(y)
    if abs(var_y) < 1e-10:
        return np.inf 
    return mean_squared_error(y, pred)/var_y

def root_mean_squared_error(y:np.ndarray, pred:np.ndarray) -> float:
    '''
    Calculates root mean squared error between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        RMSE in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    return np.sqrt(mean_squared_error(y, pred))

def normalized_root_mean_squared_error(y, pred, norm_type: str = "range") -> float:
    '''
    Calculates normalized root mean squared error between true values and prediction.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        NRMSE in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    # Calculate normalization factor
    if norm_type == "mean":
        normalization_factor = np.mean(y)
    elif norm_type == "range":
        normalization_factor = np.max(y) - np.min(y)
    elif norm_type == "std":
        normalization_factor = np.std(y)
    else:
        raise ValueError(f"Invalid norm_type '{norm_type}'. Choose from 'mean', 'range', or 'std'.")

    
    if normalization_factor == 0:
        return np.inf
    return root_mean_squared_error(y, pred)/normalization_factor

def mean_error_description_length(y, pred):
    '''
    Calculates the average number of bits needed to represent the rediduals.

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        MEDL in [0, inf)
    '''
    if np.any(np.isnan(pred)):
        return np.inf
    valid_idx = np.where(np.isnan(pred)==False)
    if len(valid_idx) == 0:
        return 1000000
    if isinstance(np.mean((pred-y)**2), complex):
        return 1000000
    else:
        try:
            return np.mean(np.log2(1+abs(pred[valid_idx]-y[valid_idx])*2**30))
        except:
            return np.mean(np.log2(1+abs(pred-y)*2**30))

####################################################################################################
# Complexity metrics
####################################################################################################

def expr_tree_ops(expr:sp.Expr) -> int:
    '''
    Calculates number of operations in expression tree according to sympy.

    Params:
        expr... sympy expression

    Returns:
        number of operations
    '''
    return sp.count_ops(expr)

def expr_tree_bits(expr:sp.Expr) -> float:
    '''
    Calculates number of bits needed to represent expression.

    Params:
        expr... sympy expression

    Returns:
        number of bits
    '''

    expr = sp.parse_expr(str(expr))
    compl = 0

    is_atomic_number = lambda expr: expr.is_Atom and expr.is_number
    numbers_expr = [subexpression for subexpression in sp.preorder_traversal(expr) if is_atomic_number(subexpression)]

    for j in numbers_expr:
        if j.is_real:
            compl = compl + utils.get_number_complexity(float(j), use_number_snapping=True)
        else:
            print(f"Warning: complex number encountered in expression: {expr}, number: {j}. Workaround: use abs(number) instead.")
            compl += utils.get_number_complexity(float(abs(j)), use_number_snapping=True)

    n_variables = len(expr.free_symbols)
    n_operations = expr_tree_ops(expr)

    if n_operations!=0 or n_variables!=0:
        compl += (n_variables+n_operations)*np.log2((n_variables+n_operations))

    return compl

def expr_tree_size(expr:sp.Expr) -> int:
    '''
    Calculates number of nodes in expression tree according to sympy.

    Params:
        expr... sympy expression

    Returns:
        number of nodes
    '''
    return len(list(sp.preorder_traversal(expr)))

####################################################################################################
# Tradeoff metrics
####################################################################################################

def pareto_score(y:np.ndarray, pred:np.ndarray, expr:sp.Expr, norm:str = "L2")-> float:
    '''
    Calculates a tradeoff score between MEDL and Complexity in Bits.
    Distance from the optimal pareto point (0, 0)

    Params:
        y... true dependent values
        pred... predicted dependent values

    Returns:
        MEDL in [0, inf)
    '''
    expression_complexity_in_bits = expr_tree_bits(expr)
    loss_complexity_in_bits = mean_error_description_length(y, pred)

    if norm == "L1":
        pareto_score = expression_complexity_in_bits + loss_complexity_in_bits
    elif norm == "L2":
        pareto_score = np.sqrt(np.square(expression_complexity_in_bits) + np.square(loss_complexity_in_bits))
    return pareto_score
