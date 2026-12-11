import sympy
import warnings
import numpy as np
import itertools

import sklearn
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.preprocessing import PolynomialFeatures

import numbers


'''
Classical Regressors
'''
  
class PolyReg(sklearn.base.BaseEstimator, sklearn.base.RegressorMixin):
    '''
    Regressor based on Polynomial Regression
    '''
    def __init__(self, degree:int = 2, alpha:float = 0.0, verbose:int = 0, random_state:int = 0, **params):
        self.alpha = alpha
        self.degree = degree
        self.poly = PolynomialFeatures(degree=self.degree, include_bias=False)
        if self.alpha == 0.0:
            self.regr = LinearRegression()
        else:
            self.regr = Ridge(alpha=self.alpha, max_iter=100000)

        self.X = None
        self.y = None
        self.verbose = verbose
        self.random_state = random_state
        
    def fit(self, X, y, verbose=0):
        assert len(y.shape) == 1
        self.y = y.copy()

        if len(X.shape) == 1:
            self.X = X.reshape(-1, 1).copy()
        else:
            self.X = X.copy()
        X_poly = self.poly.fit_transform(self.X)
        self.regr.fit(X_poly, self.y)

    def predict(self, X):
        assert self.X is not None
        X_poly = self.poly.fit_transform(X)
        pred = self.regr.predict(X_poly)
        return pred

    def model(self):
        assert self.X is not None
        names = [sympy.symbols(f'x_{i}', real = True) for i in range(self.X.shape[1])]

        X_idxs = np.arange(self.X.shape[1])
        X_poly = []
        for degree in range(1, self.degree+1):   
            poly_idxs = itertools.combinations_with_replacement(X_idxs, degree)
            for idxs in poly_idxs:
                prod = 1
                for i in idxs:
                    prod = prod*names[i]
                X_poly.append(prod)

        expr = self.regr.intercept_
        for x_name, alpha in zip(X_poly, self.regr.coef_):
            expr += alpha*x_name
        return expr

class LinReg(sklearn.base.BaseEstimator, sklearn.base.RegressorMixin):
    '''
    Regressor based on Linear Regression
    '''
    def __init__(self, regr = None, X = None, y = None, verbose:int = 0, random_state:int = 0, **kwargs):
        
        if regr is None:
            self.regr = LinearRegression()
        else:
            self.regr = regr
        self.X = X
        self.y = y
        self.verbose = verbose
        self.random_state = random_state
        
    def fit(self, X, y, verbose=0):
        assert len(y.shape) == 1
        self.y = y.copy()

        if len(X.shape) == 1:
            self.X = X.reshape(-1, 1).copy()
        else:
            self.X = X.copy()
        self.regr.fit(self.X, self.y)
        return self

    def predict(self, X):
        assert self.X is not None, 'call .fit() first!'
        pred = self.regr.predict(X)
        return pred
    
    def model(self):
        assert self.X is not None
        names = [sympy.symbols(f'x_{i}', real = True) for i in range(self.X.shape[1])]
        expr = self.regr.intercept_
        for x_name, alpha in zip(names, self.regr.coef_):
            expr += alpha*x_name
        return expr

'''
Symbolic Regressors
'''
class UDFS(sklearn.base.BaseEstimator, sklearn.base.RegressorMixin):
    '''
    Regressor based on DAGSearch
    https://github.com/kahlmeyer94/DAG_search
    '''
    def __init__(self, use_aug = False, n_consts = 1, processes:int = 1, verbose:int = 0, random_state:int = 0, **params):
        
        self.verbose = verbose
        self.random_state = random_state
        self.processes = processes
        self.use_aug = use_aug
        self.n_consts = n_consts
        
        import DAG_search
        from DAG_search import dag_search
        from DAG_search import augmentations

        # use regressor
        


        params['random_state'] = self.random_state
        params['processes'] = self.processes

        est = dag_search.DAGRegressor(**params) # UDFS
        est.max_time = 900.0
        est.n_calc_nodes = 2
        est.k = self.n_consts
        est.max_orders = int(1e5)

        if self.use_aug:
            self.regressor_dag = augmentations.AugmentationRegressor(regr_search = est) # UDFS + Aug
            
        else:
            self.regressor_dag = est # UDFS
            
        self.verbose = verbose
        self.X = None
        self.y = None
        self.positives = []
        
    def fit(self, X, y, verbose = 0):
        verbose = self.verbose
        assert len(y.shape) == 1
        self.positives = np.all(X > 0, axis = 0)
        self.y = y.copy()

        if len(X.shape) == 1:
            self.X = X.reshape(-1, 1).copy()
        else:
            self.X = X.copy()

        self.regressor_dag.fit(self.X, self.y, verbose = verbose)

    def predict(self, X):
        assert self.X is not None
        pred = self.regressor_dag.predict(X)
        return pred

    def model(self):
        assert self.X is not None
        expr = self.regressor_dag.model()
        for x in expr.free_symbols:
            idx = int(str(x).split('_')[-1])
            if self.positives[idx]:
                expr = expr.subs(x, sympy.Symbol(str(x), positive = True))
        return expr

class PySR(sklearn.base.BaseEstimator, sklearn.base.RegressorMixin):
    '''
    Regressor based on PySR
    '''
    def __init__(self, verbose:int = 0, random_state:int = 0, crossover_prob:float = 0.066, **params):
        
        self.verbose = verbose
        self.random_state = random_state
        self.crossover_prob = crossover_prob
        
        # pip install pysr
        # https://github.com/MilesCranmer/PySR
        from pysr import PySRRegressor
        self.tmp_dir = 'pysr_tmp'

        
        params['progress'] = False
        params['temp_equation_file'] = True
        #params['tempdir'] = self.tmp_dir
        params['delete_tempfiles'] = True



        if 'crossover_probability' not in params:
            params['crossover_probability'] = self.crossover_prob
        if 'verbosity' not in params:
            params['verbosity'] = self.verbose
        if 'random_state' not in params:
            params['random_state'] = random_state
        if 'binary_operators' not in params:
            params['binary_operators'] = ["+", "*", "-", "/"]
        if 'unary_operators' not in params:
            params['unary_operators'] = ["cos", "exp", "sin", "log", "sqrt"]
        self.regr = PySRRegressor(**params)
        self.X = None
        self.y = None
        self.positives = []
        
    def fit(self, X, y):
        assert len(y.shape) == 1
        self.positives = np.all(X > 0, axis = 0)
        self.y = y.copy()

        if len(X.shape) == 1:
            self.X = X.reshape(-1, 1).copy()
        else:
            self.X = X.copy()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.regr = self.regr.fit(X, y)

        self.expr = self.regr.get_best()['equation']
        self.expr = sympy.sympify(self.expr)

        subs_dict = {}
        for s in self.expr.free_symbols:
            str_s = str(s)
            idx = int(str_s[1:])
            subs_dict[s] = sympy.Symbol(f'x_{idx}')
        self.expr = self.expr.subs(subs_dict)

        for x in self.expr.free_symbols:
            idx = int(str(x).split('_')[-1])
            if self.positives[idx]:
                self.expr = self.expr.subs(x, sympy.Symbol(str(x), positive = True))

        x_symbs = [f'x_{i}' for i in range(X.shape[1])]
        self.exec_func = sympy.lambdify(x_symbs, self.expr)
        
    def predict(self, X):
        assert hasattr(self, 'expr')

        if not hasattr(self, 'exec_func'):
            x_symbs = [f'x_{i}' for i in range(X.shape[1])]
            self.exec_func = sympy.lambdify(x_symbs, self.expr)

        pred = self.exec_func(*[X[:, i] for i in range(X.shape[1])])
        if isinstance(pred, numbers.Number):
            pred = pred*np.ones(X.shape[0])
        return pred

    def model(self):
        assert hasattr(self, 'expr')
        return self.expr
   
class GPlearn(sklearn.base.BaseEstimator, sklearn.base.RegressorMixin):
    '''
    Regressor based on gplearn.
    '''
    def __init__(self, verbose:int = 0, random_state:int = 0, **params):
        self.verbose = verbose
        self.random_state = random_state
        
        # https://gplearn.readthedocs.io/en/stable/index.html
        # pip install gplearn
        import gplearn
        from gplearn.genetic import SymbolicRegressor as GPlearnRegressor

        self.converter = {
            'add': lambda x, y : x + y,
            'sub' : lambda x, y: x - y,
            'mul': lambda x, y : x * y,
            'div' : lambda x, y: x / y,
            'neg': lambda x : -x,
            'inv': lambda x : 1/x,
            'sin' : lambda x: sympy.sin(x),
            'cos' : lambda x: sympy.cos(x),
            'log' : lambda x: sympy.log(x),
            'sqrt' : lambda x: sympy.sqrt(x),
        }
        funcs = list(self.converter.keys())
        
        params['function_set'] = funcs
        if 'verbose' not in params:
            params['verbose'] = verbose
        if 'random_state' not in params:
            params['random_state'] = random_state



        self.est_gp = GPlearnRegressor(**params)
        
        self.X = None
        self.y = None
        self.positives = []
        
    def fit(self, X, y, verbose=0):
        assert len(y.shape) == 1
        self.positives = np.all(X > 0, axis = 0)
        self.y = y.copy()
        if len(X.shape) == 1:
            self.X = X.reshape(-1, 1).copy()
        else:
            self.X = X.copy()
        for i in range(self.X.shape[1]):
            self.converter[f'X{i}'] = sympy.symbols(f'x_{i}', real = True)
        self.est_gp.fit(self.X, self.y)

        for i in range(self.X.shape[1]):
            self.converter[f'X{i}'] = sympy.symbols(f'x_{i}', real = True, positive = self.positives[i])
        self.expr = sympy.sympify(str(self.est_gp._program), locals=self.converter)
        for x in self.expr.free_symbols:
            idx = int(str(x).split('_')[-1])
            if self.positives[idx]:
                self.expr = self.expr.subs(x, sympy.Symbol(str(x), positive = True))

        x_symbs = [f'x_{i}' for i in range(X.shape[1])]
        self.exec_func = sympy.lambdify(x_symbs, self.expr)
        return self

    
    def predict(self, X):
        assert hasattr(self, 'expr')

        if not hasattr(self, 'exec_func'):
            x_symbs = [f'x_{i}' for i in range(X.shape[1])]
            self.exec_func = sympy.lambdify(x_symbs, self.expr)

        pred = self.exec_func(*[X[:, i] for i in range(X.shape[1])])
        if isinstance(pred, numbers.Number):
            pred = pred*np.ones(X.shape[0])
        return pred

    def model(self):
        assert hasattr(self, 'expr')
        return self.expr
        
