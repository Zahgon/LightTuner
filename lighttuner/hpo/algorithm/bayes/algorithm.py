import warnings
from queue import Queue
from threading import Lock, Event
from typing import Dict, Any, Tuple, Callable, List, Optional

import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern

from .allocation import hyper_to_bound
from .utils import ensure_rng, UtilityFunction, acq_max
from ..base import BaseAlgorithm, OptimizeDirection, BaseConfigure, BaseSession, Task
from ...utils import ThreadService, ServiceNoLongerAccept


class BayesConfigure(BaseConfigure):

    def init_steps(self, steps: int):
        pass

    def set_utils(self, acq=..., kappa=..., kappa_decay=..., kappa_decay_delay=..., xi=...):
        pass

    def set_gp_params(self, **gp_params):
        pass


class BayesAlgorithm(BaseAlgorithm):
    # noinspection PyUnusedLocal
    def __init__(
        self,
        opt_direction: OptimizeDirection,
        seed: Optional[int] = None,
        max_steps: Optional[int] = None,
        init_steps: int = 5,
        acq='ucb',
        kappa=2.576,
        kappa_decay=1,
        kappa_decay_delay=0,
        xi=0.0,
        gp_params: Optional[Dict] = None,
        **kwargs
    ):
        BaseAlgorithm.__init__(self, **kwargs)
        self.opt_direction = OptimizeDirection.loads(opt_direction)
        self.random_seed = seed
        self.max_steps = max_steps
        self.init_steps = init_steps
        self.fit_steps = 1  # fit every time receiving new result
        self.util_args = (acq, kappa, kappa_decay, kappa_decay_delay, xi)
        self.gp_params = dict(gp_params or {})

    def get_session(self, space, service: ThreadService) -> 'BayesSession':
        pass


class BayesSession(BaseSession):

    def __init__(self, algorithm: BayesAlgorithm, space, service: ThreadService):
        BaseSession.__init__(self, space, service)
        self.__algorithm: BayesAlgorithm = algorithm

        self._pbounds: List[Tuple[float, float]] = []
        self._pfuncs: List[Callable[[
            float,
        ], Any]] = []
        for hv in self.vsp:
            (l, r), post = hyper_to_bound(hv)
            self._pbounds.append((l, r))
            self._pfuncs.append(post)

        self._random = ensure_rng(self.__algorithm.random_seed)
        self._space_dim = len(self._pbounds)
        self._space_bounds = np.array(self._pbounds, dtype=np.float64)
        self._space_params = np.empty(shape=(0, self._space_dim))
        self._space_target = np.empty(shape=0)

        self._opt_x_queue = Queue()
        self._opt_regressor = GaussianProcessRegressor(
            kernel=Matern(nu=2.5),
            alpha=1e-6,
            normalize_y=True,
            n_restarts_optimizer=5,
            random_state=self._random,
        )
        self._opt_regressor.set_params(**self.__algorithm.gp_params)

        self._is_fitted = Event()
        self._last_fit_position = 0
        self._fit_sample_lock = Lock()
        self._step_count, self._max_step = 0, self.__algorithm.max_steps

        acq, kappa, kappa_decay, kappa_decay_delay, xi = self.__algorithm.util_args
        self._util = UtilityFunction(acq, kappa, xi, kappa_decay, kappa_decay_delay)

    @property
    def opt_direction(self) -> OptimizeDirection:
        pass

    def _direction_postprocess(self, v):
        pass

    def _create_new_sample(self) -> np.ndarray:
        pass

    def _space_append(self, x: np.ndarray, y: float):
        pass

    def _space_fit(self):
        pass

    def _return_on_success(self, task: Task, retval: Any):
        pass

    def _run(self):
        pass
