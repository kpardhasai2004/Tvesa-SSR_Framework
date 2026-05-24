class Signal:
    """
    Reactive signal for managing state.
    Automatically notifies subscribers on state changes.
    """

    def __init__(self, value):
        self._value = value
        self._subscribers = []

    def get(self):
        return self._value

    def set(self, value):
        if self._value != value:
            self._value = value
            self._notify_subscribers()

    def subscribe(self, callback):
        self._subscribers.append(callback)

    def _notify_subscribers(self):
        for callback in self._subscribers:
            callback(self._value)


def signal(initial_value):
    """
    Create a new reactive signal.
    
    Args:
        initial_value: The initial value of the signal
        
    Returns:
        A Signal instance
    """
    return Signal(initial_value)


# Example usage:
# count = Signal(0)
# count.subscribe(lambda val: print(f"Count updated to {val}"))
# count.set(1)
