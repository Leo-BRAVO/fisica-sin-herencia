#########################################################
# Running the benchmark on a sklearn type regressor.
#########################################################
import pandas as pd
import numpy as np
import sympy as sp
import utils
import os
import sklearn
from tqdm import tqdm
import ast
import warnings


def get_samples(a:float, b:float, N:int, dtype:str, max_parts:int = 3) -> np.ndarray:
    """
    Generate mixed samples for a given interval.

    Parameters	
    ----------
    a : float
        The lower bound of the interval
    b : float
        The upper bound of the interval
    N : int
        The number of samples
    dtype : str
        The type of samples to generate
        'float' or 'int'
    max_parts : int
        The maximum number of mixture parts

    Returns
    -------
    x : np.ndarray 1D
        The samples

    """
    assert b >= a, f'Upper interval bound {b} must be >= lower interval bound {a}.'
    if N == 0:
        return np.array([])
    distr_dict = {
        'uniform' : lambda p, n: np.random.rand(n)*(p[1]- p[0])+p[0],
        'normal' : lambda p, n: np.random.normal(loc = p[0], scale = p[1], size = n),
        'uniform_int' : lambda p, n: np.random.randint(low = p[0], high = p[1]+1, size = n),
        'normal_int' : lambda p, n: np.random.binomial(n = p[1]-p[0], p = p[2], size = n) + p[0],
    }
    n_parts = np.random.randint(1, max_parts+1)
    weights = np.random.rand(n_parts)
    weights /= weights.sum()
    n_points = (weights*N).astype(int)
    if len(weights) > 1:
        n_points[0] = N - n_points[1:].sum()
    x = []
    for i in range(n_parts):
        if dtype == 'int':
            distr_type = np.random.choice([x for x in distr_dict.keys() if 'int' in x])
        else:
            distr_type = np.random.choice([x for x in distr_dict.keys() if 'int' not in x])

        n = n_points[i]
        if distr_type == 'uniform':
            p = np.sort(np.random.rand(2))*(b-a) + a
        elif distr_type == 'uniform_int':
            p = np.sort(np.random.randint(low = a, high = b+1, size = 2))
        elif distr_type == 'normal':
            # normal
            p_mean = np.random.rand()*(b-a) + a
            p_std = min(b-p_mean, p_mean-a)/3
            p = np.array([p_mean, p_std])
        elif distr_type == 'normal_int':
            p = np.sort(np.random.randint(low = a, high = b+1, size = 2))
            p = np.array([p[0], p[1], 0.5])

        x.append(distr_dict[distr_type](p, n))
    
    x = np.concatenate(x)
    # clip to [a, b]
    x[x < a] = a
    x[x > b] = b   
    return x.astype(float)

def generate_problem(expression:str, support:list, n_samples_per_dim:int, alpha:float, dtype:str) -> dict:
    """
    Generate a single regression problem.

    Parameters
    ----------
    expression : str
        The ground truth sympy expression
    support : list
        The domain of the problem
    n_samples_per_dim : int
        The number of samples per dimension
    alpha : float
        Sets the starting point of the training interval that is used for training
        Has to be in (0, 1.0)
    dtype : str
        The type of samples to generate
        'float' or 'int'
    Returns
    -------
    problem : dict
        A dictionary containing the problem
        keys: 'expression', 'X', 'y', 'X_eval', 'y_eval'
    """
    ret = {}
    n_dummy = np.random.randint(0, 2)
    n_samples = n_samples_per_dim*(len(support) + n_dummy)

    valid_data = False

    
    # generate data
    X = []
    X_eval = []
    for i in range(len(support)):
        a, b = support[i]
        if a == b:
            X.append(get_samples(a, b, n_samples, dtype))
            X_eval.append(get_samples(a, b, n_samples, dtype))
        else:
            # select two points a1, b1 within [a, a1, b1, b]
            # train interval = [a1, b1], test interval = [a, a1] U [b1, b]

            a1 = a + alpha*(b-a)/2
            a1 = max(a1, a)
            b1 = a1 + (b-a)/2 # fixed size, but different starting point
            b1 = min(b1, b)

            if dtype == 'int':
                a1 = np.floor(a1)
                b1 = np.ceil(b1)

            x_i = get_samples(a1, b1, n_samples, dtype)
            X.append(x_i)
            
            n1, n2 = a1 - a, b - b1

            if n1 + n2 == 0:
                X_eval.append(get_samples(a, b, n_samples, dtype))
            else:
                N = int(n1*n_samples/(n1 + n2))
                x_i1 = get_samples(a, a1, N, dtype)
                x_i2 = get_samples(b1, b, n_samples-len(x_i1), dtype)  
                X_eval.append(np.concatenate([x_i1, x_i2]))

    X = np.column_stack(X)
    #X = np.round(X, 10) # to reduce memory usage in json

    X_eval = np.column_stack(X_eval)
    #X_eval = np.round(X_eval, 10)

    y = utils.predict(expression, X)
    y_eval = utils.predict(expression, X_eval)


    # resample from valid values
    valid_mask = np.isfinite(y)

    if np.sum(~valid_mask) > 0:
        y[~valid_mask] = np.random.choice(y[valid_mask], size = np.sum(~valid_mask), replace = True)
    valid_mask = np.isfinite(y_eval)
    if np.sum(~valid_mask) > 0:
        y_eval[~valid_mask] = np.random.choice(y_eval[valid_mask], size = np.sum(~valid_mask), replace = True)


    # add dummy variables as permutations of the original variable values
    X_dummy = np.random.choice(X.flatten(), size = (len(X), n_dummy), replace = True)
    X_dummy_eval = np.random.choice(X_eval.flatten(), size = (len(X_eval), n_dummy), replace = True)
    X = np.column_stack([X, X_dummy])
    X_eval = np.column_stack([X_eval, X_dummy_eval])

    ret['expression'] = expression
    ret['X'] = X
    ret['y'] = y
    ret['X_eval'] = X_eval
    ret['y_eval'] = y_eval
    return ret

def generate_problems(problem_list:list, samples_per_dim:list, noise_prob:float, alphas:list, verbose:bool = True) -> list:
    """
    Generate a list of problems for the competition.

    Parameters
    ----------
    problem_list : list
        A list of dictionaries containing the problems to generate
        keys: 'expression', 'support', 'dtype'
    samples_per_dim: list
        The number of samples per dimension to generate
    noise_prob: float
        The probability of adding noise to the problem
    seed : int
        The seed for the random number generator
    alphas : list
        The alpha values to use for the training interval
    verbose : bool
        Whether to print progress messages

    Returns
    -------
    problems : list
    """

    problems = []
    if verbose:
        pbar = tqdm(problem_list, desc='Generating problems')
    else:
        pbar = problem_list
    # generate problems for each expression
    for problem_dict in pbar:
        expression = problem_dict['expression']
        support = problem_dict['support']   
        dtype = problem_dict['dtype']
        for alpha in alphas:
            for n_samples_per_dim in samples_per_dim:
                ret_dict = generate_problem(expression, support, n_samples_per_dim, alpha, dtype)
                problems.append(ret_dict)

    # add noise to problems
    noise_levels = [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1]
    for problem in problems:
        X = problem['X']
        y = problem['y']
        if np.random.rand() < noise_prob:
            noise_level = np.random.choice(noise_levels)
            X, y, noise_level = utils.add_noise(X, y, noise_level)
        else:
            noise_level = 0.0
        problem['X'] = X
        problem['y'] = y
        problem['noise'] = noise_level

    # shuffle variables + datapoints in each problem
    for problem in problems:
        expression = problem['expression']
        X = problem['X']
        X_eval = problem['X_eval']
        y = problem['y']
        y_eval = problem['y_eval']

        # shuffle variables
        var_idxs = np.arange(X.shape[1])
        np.random.shuffle(var_idxs)
        X = X[:, var_idxs]
        X_eval = X_eval[:, var_idxs]

        transl_dict = {f'x_{j}' : f'v_{i}' for i, j in enumerate(var_idxs)}
        for i in range(X.shape[1]):
            expression = expression.replace(f'x_{i}', transl_dict[f'x_{i}'])
        expression = expression.replace('v_', 'x_')

        # shuffle datapoints
        idxs = np.arange(X.shape[0])
        np.random.shuffle(idxs)
        X = X[idxs]
        y = y[idxs]
        
        idxs = np.arange(X_eval.shape[0])
        np.random.shuffle(idxs)
        X_eval = X_eval[idxs]
        y_eval = y_eval[idxs]

        problem['expression'] = expression
        problem['X'] = X
        problem['X_eval'] = X_eval
        problem['y'] = y
        problem['y_eval'] = y_eval

    # shuffle problems
    problem_idxs = np.arange(len(problems))
    np.random.shuffle(problem_idxs)
    problems = [problems[i] for i in problem_idxs]
    return problems

def generate_dataset(seed:int, dataframe:pd.DataFrame, samples_per_dim:list = [100], noise_prob:float = 0.2, alphas:list = [0.0, 0.5, 1.0], verbose = True, **params) -> list:
    """
    Generate a dataset for a given dataset folder.

    Parameters
    ----------
    seed : int
        The seed for the random number generator
    dataframe : pd.DataFrame
        A dataframe containing the problems to generate
    samples_per_dim : list
        The number of samples per dimension to generate
    noise_prob : float
        The probability of adding noise to the problem
    alphas : list
        The alpha values to use for the training interval
    verbose : bool
        Whether to print progress messages

    Returns
    -------
    problems : list of dictionaries containing
    'expr' : ground truth expression string
    'X' : independent variables matrix
    'y' : dependent variable array
    'X_eval' : independent variables matrix for evaluation
    'y_eval' : dependent variable array for evaluation
    'noise' : noise level added to the training data
    """
    # IMPORTANT: force seed to int
    seed = int(seed)
    np.random.seed(seed)

    # TODO: adjust quickstart to load from dataframe
    # todo: adjust readme to load from dataframe


    # loading problems

    expressions = dataframe['expression']
    supports = dataframe['support']
    dtypes = dataframe['dtype']

    if verbose:
        print(f"Generating {len(expressions)} problems...")
    problem_list = [{'expression' : expr, 'support' : ast.literal_eval(supp), 'dtype' : t} for expr, supp, t in zip(expressions, supports, dtypes)]

    

    # generating regression problems
    if verbose:
        print('done.')
        print(f"Generating {len(samples_per_dim)*len(alphas)} regression problems per problem...")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        problem_dict = generate_problems(problem_list=problem_list, samples_per_dim = samples_per_dim, noise_prob=noise_prob, alphas = alphas, verbose=verbose)
    if verbose:
        print(f"done.")
    return problem_dict

def run_training(regressor:sklearn.base.RegressorMixin, problems:list, output_dir:str = 'results', overwrite:bool = True, verbose:bool = True, **params) -> list:
    """
    Run the regressors on the generated problems.

    Parameters
    ----------
    regressor : regression algorithm to use. Must have .model() function!
    problems : list of dictionaries containing
        'expr' : ground truth expression string
        'X' : independent variables matrix
        'y' : dependent variable array
        'X_eval' : independent variables matrix for evaluation
        'y_eval' : dependent variable array for evaluation
        'noise' : noise level added to the training data
    output_dir : str
        The directory to save the results to
    overwrite : bool
        Whether to overwrite the results if they already exist
        (default: True)

    Returns
    -------
    list of expression strings

    """
    # check if regressor has neccessary functions
    assert hasattr(regressor, 'model') and callable(regressor.model), 'Regressor must have a model() function!'
    assert hasattr(regressor, 'fit') and callable(regressor.fit), 'Regressor must have a fit() function!'

    if output_dir == '':
        output_dir = os.path.join(os.getcwd())
    # create output dir if it does not exist
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(output_dir, f"expressions.txt")
    if os.path.exists(output_file) and not overwrite:
        with open(output_file, 'r', encoding='utf8') as fp:
            lines = fp.readlines()
        results_list = [line.strip() for line in lines]
    else:
        results_list = []
        if os.path.exists(output_file):
            os.remove(output_file)

    
    # run evaluation on each problem and save results to json file
    k = len(results_list)
    for i, problem in enumerate(problems[k:]):
        if verbose:
            print(f"Evaluating problem {i+k+1}/{len(problems)}")
        
        X_train = problem['X']
        y_train = problem['y']
        # fit regressor to data
        try:
            regressor.fit(X_train, y_train)
            expr_est = regressor.model()
        except Exception as e:
            if verbose:
                print(f"Failed to fit regressor: {e}")
            expr_est = sp.sympify('0')
        results_list.append(str(expr_est))

        # save results to txt
        with open(output_file, 'a+', encoding='utf8') as fp:
            fp.write(str(expr_est) + '\n')
    
    return results_list

def evaluate_results(problems:list, eval_metrics:dict, output_dir:str = 'results', verbose:bool = True, **params) -> pd.DataFrame:
    """
    Evaluate the results of the regression problems.

    Parameters
    ----------
    problems : list of dictionaries containing
        'expr' : ground truth expression string
        'X' : independent variables matrix
        'y' : dependent variable array
        'X_eval' : independent variables matrix for evaluation
        'y_eval' : dependent variable array for evaluation
        'noise' : noise level added to the training data
    
    eval_metrics : dict
        A dictionary containing the evaluation metrics to use
        keys: 'symbolic', 'complexity', 'accuracy', 'error'
        values: dict of metric functions to use for each category
        (See metrics.py for available metrics)

    output_dir : str
        The directory to save the results to
    
    verbose : bool
        if true, print progress messages

    Returns
    -------
    df : pandas DataFrame
        A dataframe containing the results of the evaluation
    """


    load_file = os.path.join(output_dir, f"expressions.txt")
    output_file = os.path.join(output_dir, f"results.csv")    
    assert os.path.exists(load_file), f"Loading results failed, file {load_file} does not exist!"
    with open(load_file, 'r', encoding='utf8') as fp:
        lines = fp.readlines()
    results_list = [line.strip() for line in lines]

    df_rows = []

    pbar = enumerate(zip(problems, results_list))
    if verbose:
        pbar = tqdm(pbar, desc='Evaluating problems', total=len(results_list))

    for i, (problem, expr_est) in pbar:
        # collect problem data
        expr_est = sp.sympify(expr_est)
        expr_true = sp.sympify(problem['expression'])
        X_train = problem['X']
        y_train = problem['y']
        X_eval = problem['X_eval']
        y_eval = problem['y_eval']

        pred_train = utils.predict(expr_est, X_train)
        pred_eval = utils.predict(expr_est, X_eval)

        # evaluate each metric and save results to json file
        results = {}
        for metric_cat in eval_metrics:
            for metric_name, metric_func in eval_metrics[metric_cat].items():
                
                if metric_cat in ['symbolic', 'complexity']:
                    X_all = np.row_stack([X_train, X_eval])
                    y_all = np.concatenate([y_train, y_eval])
                    results[metric_name] = metric_func(X_all, y_all, expr_true, expr_est, pred_train)
                else:
                    results[f'{metric_name}_train'] = metric_func(X_train, y_train, expr_true, expr_est, pred_train)
                    results[f'{metric_name}_eval'] = metric_func(X_eval, y_eval, expr_true, expr_est, pred_eval)
        # update results
        results['expression_true'] = str(expr_true)
        results['expression_est'] = str(expr_est)
        results['noise'] = problem['noise']
        results['problem_ID'] = i
        df_rows.append(results)

    # save results to csv file
    df = pd.DataFrame(df_rows)
    df.to_csv(output_file, index=False, encoding='utf8')
    return df


