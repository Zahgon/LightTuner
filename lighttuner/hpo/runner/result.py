import statistics
from typing import Callable, Any

from hbutils.expression import GeneralExpression, efunc, raw

from ..utils import is_function


class _ResultExpression(GeneralExpression):

    def is_(self, obj):
        pass

    def len(self):
        pass

    def abs(self):
        pass

    def isinstance_(self, obj):
        pass

    def sum(self):
        pass

    def mean(self):
        return self._func(lambda x: float(statistics.mean(x)), self)

    def stdev(self):
        pass


R = _ResultExpression()


def _to_expr(e) -> _ResultExpression:
    if isinstance(e, _ResultExpression):
        return e
    elif is_function(e):
        return _ResultExpression(e)
    else:
        return _ResultExpression(lambda x: e)


def _to_callable(e) -> Callable[[
        Any,
], Any]:
    return efunc(_to_expr(e))
