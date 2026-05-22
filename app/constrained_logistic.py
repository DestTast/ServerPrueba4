"""Regresion logistica con restricciones de signo clinico.

El backend solo necesita cargar el estimador y usar predict_proba. El metodo
fit importa scipy de forma diferida para no exigir scipy en inferencia.
"""

from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin


class ConstrainedLogisticRegression(ClassifierMixin, BaseEstimator):
    _estimator_type = "classifier"

    def __init__(self, sign_constraints=None, C=1.0, max_iter=2000, min_abs_coef=0.0):
        self.sign_constraints = sign_constraints
        self.C = C
        self.max_iter = max_iter
        self.min_abs_coef = min_abs_coef

    def fit(self, X, y, sample_weight=None):
        from scipy.optimize import minimize

        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        n, p = X.shape

        if sample_weight is None:
            pos = y.mean()
            w_pos = 0.5 / pos
            w_neg = 0.5 / (1 - pos)
            sample_weight = np.where(y == 1, w_pos, w_neg)
        sample_weight = np.asarray(sample_weight, dtype=float)
        lam = 1.0 / self.C

        def sigmoid(z):
            return 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))

        def objective(theta):
            intercept = theta[0]
            beta = theta[1:]
            z = intercept + X @ beta
            loss = np.average(np.logaddexp(0, z) - y * z, weights=sample_weight)
            penalty = 0.5 * lam * float(beta @ beta) / n
            return loss + penalty

        def gradient(theta):
            intercept = theta[0]
            beta = theta[1:]
            z = intercept + X @ beta
            p_hat = sigmoid(z)
            err = (p_hat - y) * sample_weight
            err = err / sample_weight.mean() / n
            grad_intercept = err.sum()
            grad_beta = X.T @ err + lam * beta / n
            return np.r_[grad_intercept, grad_beta]

        constraints = self.sign_constraints or [0] * p
        bounds = [(None, None)]
        for sign in constraints:
            if sign > 0:
                bounds.append((self.min_abs_coef, None))
            elif sign < 0:
                bounds.append((None, -self.min_abs_coef))
            else:
                bounds.append((None, None))

        result = minimize(
            objective,
            np.zeros(p + 1),
            jac=gradient,
            bounds=bounds,
            method="L-BFGS-B",
            options={"maxiter": self.max_iter},
        )
        if not result.success:
            raise RuntimeError(result.message)

        self.intercept_ = np.array([result.x[0]])
        self.coef_ = np.array([result.x[1:]])
        self.classes_ = np.array([0, 1])
        return self

    def decision_function(self, X):
        X = np.asarray(X, dtype=float)
        return self.intercept_[0] + X @ self.coef_[0]

    def predict_proba(self, X):
        z = self.decision_function(X)
        p = 1.0 / (1.0 + np.exp(-np.clip(z, -500, 500)))
        return np.c_[1 - p, p]

    def predict(self, X):
        return (self.predict_proba(X)[:, 1] >= 0.5).astype(int)
