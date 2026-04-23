from enum import Enum
from typing import Dict, Any, Callable, Type, Union

_EventType = Union[Type[Enum], list, tuple]


def _auto_members(events: _EventType):
    pass


class EventModel:
    """
    Overview:
        Event processing model.
    """

    def __init__(self, events: _EventType):
        """
        Constructor of :class:`EventModel`.

        :param events: All the events, can be an enum class or a list of strings.
        """
        self.__listeners: Dict[Any, Dict[str, Callable]] = {event: {} for event in _auto_members(events)}

    def _event(self, event) -> Dict[str, Callable]:
        pass

    def bind(self, event, callback: Callable, name: str = None):
        """
        Bind callback function to an event model.

        :param event: Event to be bound to.
        :param callback: Callback function.
        :param name: Name of this callback, default is ``None`` which means the name of given ``callback`` \
            will be used as name.
        """
        pass

    def unbind(self, event, name: Union[str, Callable]):
        """
        Unbind callback function from an event model.

        :param event: Event to be unbound from.
        :param name: Name of the callback, if a callable object is given, its name will be used.
        """
        pass

    def unbind_all(self, event):
        """
        Unbind all the callback functions of the given ``event``.

        :param event: Event to be unbound from.
        """
        pass

    def trigger(self, event, *args, **kwargs):
        """
        Event is triggered, notify the callbacks.

        :param event: Event that is triggered.
        :param args: Positional arguments for callback functions.
        :param kwargs: Key-value arguments for callback functions.
        """
        pass
