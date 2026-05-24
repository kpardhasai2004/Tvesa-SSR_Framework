class DOMDiff:
    """
    DOM diffing engine to calculate minimal updates.
    Compares old and new DOM trees and generates patches.
    """

    @staticmethod
    def diff(old_tree, new_tree):
        """
        Calculate the difference between two DOM trees.
        Returns a list of patches.
        """
        patches = []
        # Example: Compare root nodes
        if old_tree != new_tree:
            patches.append({
                "type": "replace",
                "target": old_tree.get("id"),
                "value": new_tree
            })
        return patches

# Example usage:
# old_tree = {"id": "counter", "content": "<h1>0</h1>"}
# new_tree = {"id": "counter", "content": "<h1>1</h1>"}
# patches = DOMDiff.diff(old_tree, new_tree)
# print(patches)
