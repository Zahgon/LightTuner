from functools import reduce
from operator import __mul__
from typing import Optional, Any, Tuple, Set

from hbutils.string import plural_word

from .allocation import make_native_random, random_space_value
from ..base import BaseConfigure, BaseAlgorithm, BaseSession, Task
from ...space import ContinuousSpace
from ...utils import ThreadService, ServiceNoLongerAccept
from ...value import HyperValue


class RandomConfigure(BaseConfigure):

    def seed(self, s: Optional[int] = None):
        self._settings['seed'] = s
        return self


class RandomAlgorithm(BaseAlgorithm):

    def __init__(self, seed=None, max_steps=None, **kwargs):
        BaseAlgorithm.__init__(self, seed=seed, max_steps=max_steps, **kwargs)
        self.random = make_native_random(seed)
        self.max_steps = max_steps

    def get_session(self, space, service: ThreadService) -> 'RandomSession':
        pass


class NoMoreRandomSample(Exception):
    pass


class RandomSession(BaseSession):

    def __init__(self, algorithm: RandomAlgorithm, space, service: ThreadService):
        BaseSession.__init__(self, space, service)
        self.__algorithm = algorithm

        self._limited_space: bool = not any(isinstance(hv.space, ContinuousSpace) for hv in self.vsp)
        if self._limited_space:
            self._total_pairs: Optional[int] = reduce(__mul__, (hv.space.count for hv in self.vsp))
            self._exist_pairs: Optional[Set] = set()
        else:
            self._total_pairs: Optional[int] = None
            self._exist_pairs: Optional[Set] = None

    def _random_hyper_value(self, hv: HyperValue):
        pass

    def _create_one_sample(self) -> Tuple[Any, ...]:
        pass

    def _create_new_sample(self) -> Tuple[Any, ...]:
        pass

    def _return_on_success(self, task: Task, retval: Any):
        pass

    def _run(self):
        pass
