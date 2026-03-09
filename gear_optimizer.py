import numpy as np
from pymoo.core.problem import ElementwiseProblem
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize

m_list = np.array([1,1.25,1.5,2,2.5,3,4,5,6])

def optimize_gear(T, i, multi_objective=False):
    """
    multi_objective = False : 单目标最小体积
    multi_objective = True  : 多目标 最小体积 + 最大σF裕度
    """
    class GearProblem(ElementwiseProblem):
        def __init__(self):
            super().__init__(
                n_var=3,
                n_obj=2 if multi_objective else 1,
                n_ieq_constr=2,
                xl=np.array([0, 17, 10]),
                xu=np.array([len(m_list)-1, 60, 80])
            )

        def _evaluate(self, x, out, *args, **kwargs):
            k = int(x[0])
            m = m_list[k]
            z1 = int(x[1])
            b = x[2]
            z2 = int(i * z1)

            # 目标1：体积最小
            f1 = m * (z1**2 + z2**2) * b
            # 目标2：弯曲强度裕度最大 => sigma_allow / sigma_F
            sigma_F = 200 * T / (m * z1 * b)
            sigma_allow = 300
            f2 = - (sigma_allow / sigma_F)  # 负号表示最大化

            # 单目标
            if multi_objective:
                out["F"] = [f1, f2]
            else:
                out["F"] = [f1]

            # 约束
            sigma_H = 600 * np.sqrt(T / (m**2 * z1 * b))
            g1 = sigma_H - 1100
            g2 = sigma_F - sigma_allow
            out["G"] = [g1, g2]

    problem = GearProblem()
    algorithm = NSGA2(pop_size=100)
    res = minimize(problem, algorithm, termination=('n_gen', 150), verbose=False)

    X = res.X
    F = res.F

    if X.ndim == 1:
        best_X = X
        best_F = F
    else:
        # 多目标：取体积最小的解
        best = np.argmin(F[:,0])
        best_X = X[best]
        best_F = F[best]

    k  = int(best_X[0])
    m  = m_list[k]
    z1 = int(best_X[1])
    b  = best_X[2]
    z2 = int(i * z1)
    V  = best_F[0] if not multi_objective else best_F[0]

    return m, z1, z2, b, V


