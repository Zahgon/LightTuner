import time
from textwrap import dedent
from typing import Type, Dict, Any, Callable, Tuple, Optional, Iterable, List

import inflection
from ditk.logging import getLogger, try_init_root
from hbutils.collection import nested_walk
from hbutils.scale import time_to_delta_str
from hbutils.string import plural_word

from .event import RunnerEventSet
from .model import RunResult, RunSkipped, RunFailed
from .result import R as _OR, _to_callable
from .result import _ResultExpression
from ..algorithm import BaseAlgorithm, Task
from ..utils import rchain, RankList
from ..value import HyperValue


def _find_hv(vs):
    pass


class LoggingEventSet(RunnerEventSet):

    def __init__(self, name: Optional[str]):
        try_init_root()
        self._logger = getLogger(name)

        self._algorithm_class: Optional[Type[BaseAlgorithm]] = None
        self._func = None
        self._start_time: Optional[float] = None

        self._target_name: Optional[str] = None
        self._params: Optional[List[Tuple[str, _ResultExpression]]] = None
        self._concerns: Optional[List[Tuple[str, _ResultExpression]]] = None

    def init(self, algo_cls: Type[BaseAlgorithm], settings: Dict[str, Any], func: Callable):
        pass

    def init_ok(
        self, target_name: str, params: Iterable[Tuple[str, _ResultExpression]],
        concerns: Iterable[Tuple[str, _ResultExpression]]
    ):
        pass

    def run_start(self):
        pass

    def run_complete(self, is_cond_meet: bool):
        pass

    def step(self, task: Task):
        pass

    def step_ok(self, task: Task, result: RunResult):
        pass

    def step_fail(self, task: Task, error: RunFailed):
        pass

    def step_skip(self, task: Task, error: RunSkipped):
        pass

    def step_final(self, task: Task, ranklist: RankList):
        pass

    def try_(self, task: Task, try_id: int, max_try: int):
        pass

    def try_complete(self, task: Task, try_id: int, max_try: int, metrics: Dict[str, Any]):
        pass

    def try_ok(self, task: Task, try_id: int, max_try: int, retval: Any, metrics: Dict[str, Any]):
        pass

    def try_fail(self, task: Task, try_id: int, max_try: int, error: Exception, metrics: Dict[str, Any]):
        pass

    def try_skip(self, task: Task, try_id: int, max_try: int, args: Tuple[Any, ...], metrics: Dict[str, Any]):
        pass


def escape(s: str) -> str:
    pass
