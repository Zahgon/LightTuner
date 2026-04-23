import os
import time
from functools import reduce
from threading import Lock
from typing import Tuple, Any, Type, Dict, Callable, Optional, Iterator

from hbutils.collection import nested_walk
from hbutils.reflection import sigsupply, dynamic_call

from .event import RunnerStatus, RunnerEventSet
from .log import LoggingEventSet
from .model import RunSkipped, RunResult, RunFailed, C
from .result import _to_expr, _ResultExpression
from .signal import Skip
from ..algorithm import BaseAlgorithm, OptimizeDirection, Task, BaseSession
from ..utils import ThreadService, Result, EventModel, RankList
from ..value import HyperValue


def _space_exprs(space) -> Iterator[Tuple[str, _ResultExpression]]:
    pass


def _expr_to_frank(expr):
    pass


class ParallelSearchRunner:

    def __init__(self, algo_cls: Type[BaseAlgorithm], func, silent: bool = False):
        # about algorithm
        self.__func = func
        try:
            _ = self._settings
        except AttributeError:
            self._settings: Dict[str, object] = {}  # pragma: no cover
        self._settings.update({
            'max_steps': None,
            'opt_direction': None,
            'max_workers': os.cpu_count(),
        })
        self.__algorithm_cls = algo_cls  # old_algorithm class

        # about control
        self.__max_workers = os.cpu_count()
        self.__max_try = 3
        self.__stop_condition = None

        # about target
        self.__target_key = None
        self.__target_name = 'target'

        # about rank
        self.__rank_capacity = 5
        self.__rank_concerns = []
        self.__spaces = None  # space for searching

        # about logging and events
        self.__events = EventModel(RunnerStatus)
        if not silent:
            self.add_event_set(LoggingEventSet(None))

    def add_event_set(self, e: RunnerEventSet) -> 'ParallelSearchRunner':
        pass

    def __getattr__(self, item: str) -> Callable[[
            object,
    ], 'ParallelSearchRunner']:
        if not item.startswith('_'):

            def _get_config_value(v) -> ParallelSearchRunner:
                pass

            return _get_config_value

        else:
            raise AttributeError(f'Attribute {item!r} not found.')

    def max_steps(self, n: int) -> 'ParallelSearchRunner':
        pass

    def max_workers(self, n: int) -> 'ParallelSearchRunner':
        pass

    def max_retries(self, n: int) -> 'ParallelSearchRunner':
        pass

    def stop_when(self, condition) -> 'ParallelSearchRunner':
        pass

    def maximize(self, condition, name='target') -> 'ParallelSearchRunner':
        pass

    def minimize(self, condition, name='target') -> 'ParallelSearchRunner':
        if self._opt_direction is None:
            self._settings['opt_direction'] = 'minimize'
            self.__target_key = _to_expr(condition)
            self.__target_name = name
            return self
        else:
            raise SyntaxError('Maximize or minimize condition should be assigned more than once.')

    def rank(self, n) -> 'ParallelSearchRunner':
        pass

    def concern(self, cond, name):
        pass

    @property
    def _opt_direction(self) -> Optional[OptimizeDirection]:
        pass

    def _is_result_okay(self, retval: RunResult) -> bool:
        pass

    def spaces(self, vs) -> 'ParallelSearchRunner':
        pass

    def _check_config(self):
        pass

    def run(self) -> Optional[Tuple[Any, Any, Any]]:
        pass
