import math
from typing import Tuple, Dict, Type, List, Union, Any

from hbutils.reflection import nested_for

from .allocation import allocate_continuous, allocate_separate, allocate_fixed
from ..base import BaseAlgorithm, BaseConfigure, BaseSession, Task
from ...space import ContinuousSpace, SeparateSpace, FixedSpace, BaseSpace
from ...utils import ThreadService, ServiceNoLongerAccept
from ...value import HyperValue

_ORDER_DICT: Dict[Type[BaseSpace], int] = {
    FixedSpace: 1,
    SeparateSpace: 2,
    ContinuousSpace: 3,
}


class GridConfigure(BaseConfigure):
    pass


class GridAlgorithm(BaseAlgorithm):

    def __init__(self, max_steps, **kwargs):
        BaseAlgorithm.__init__(self, max_steps=max_steps, **kwargs)
        self.max_steps = max_steps

    def get_session(self, space, service: ThreadService) -> 'GridSession':
        pass


class GridSession(BaseSession):

    def __init__(self, algorithm: GridAlgorithm, space, service: ThreadService):
        BaseSession.__init__(self, space, service)
        self.__algorithm = algorithm

        self._alloc_count = self.__algorithm.max_steps
        if self._alloc_count is None:
            self._alloc_count = +math.inf

        ordered = sorted(
            [
                ((
                    _ORDER_DICT[type(sp.space)],
                    sp.space.count if isinstance(sp.space, SeparateSpace) else 0,
                ), i, sp) for i, sp in enumerate(self.vsp)
            ]
        )
        self._ordered_vsp: Tuple[HyperValue, ...] = tuple(sp for _, _, sp in ordered)
        self._order_map: Tuple[int, ...] = tuple(i for _, i, _ in ordered)
        if math.isinf(self._alloc_count) and self._ordered_vsp \
                and isinstance(self._ordered_vsp[-1].space, ContinuousSpace):
            raise ValueError('Continuous space is not supported when max step is not assigned.')

    def _return_on_success(self, task: Task, retval: Any):
        # just do nothing at all
        # _task_id, _config, _attachment = task
        pass

    def _run(self):
        pass
