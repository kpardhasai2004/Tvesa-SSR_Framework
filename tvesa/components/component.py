from tvesa.core.node import Node

class Component:
    """
    Base class for all components in Tvesa.
    Provides lifecycle hooks and prop management.
    """

    def __init__(self, **props):
        self.props = props

    def render(self) -> Node:
        """
        Override this method to define the component's rendering logic.
        """
        raise NotImplementedError("Components must implement the render method.")

def component(func):
    """
    Decorator to define a Tvesa component.
    """
    class FunctionalComponent(Component):
        def render(self):
            return func(**self.props)

    return FunctionalComponent
