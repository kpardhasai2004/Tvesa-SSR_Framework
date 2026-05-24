# Debugging tools for Tvesa

class DebugTools:
    """
    Developer tools for debugging Tvesa components.
    """

    @staticmethod
    def log_component_tree(component):
        print("Component Tree:")
        DebugTools._print_tree(component, level=0)

    @staticmethod
    def _print_tree(component, level):
        print("  " * level + f"- {component.__class__.__name__}")
        if hasattr(component, "children"):
            for child in component.children:
                DebugTools._print_tree(child, level + 1)
