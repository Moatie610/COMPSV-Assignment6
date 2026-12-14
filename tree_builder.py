"""Startup Company Directory Tree Builder (`tree_builder.py`)."""


class EmployeeNode:
    """Represents a single employee node in the company reporting hierarchy."""

    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class TeamTree:
    """Manages a hierarchical team structure using a binary tree."""

    def __init__(self):
        self.root = None

    def insert(self, manager_name, employee_name, side, current_node=None, _is_root_call=True):
        """Recursively insert `employee_name` under `manager_name` on `left` or `right`."""
        if not isinstance(side, str) or side.strip().lower() not in ("left", "right"):
            print("❌ Side must be 'left' or 'right'.")
            return False

        side_clean = side.strip().lower()

        if self.root is None:
            print("❌ No team lead (root) exists yet. Add a team lead first.")
            return False

        if current_node is None:
            current_node = self.root

        if current_node.name == manager_name:
            if side_clean == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the LEFT of {manager_name}")
                    return True
                print(
                    f"❌ LEFT side of {manager_name} is already occupied by {current_node.left.name}."
                )
                return False

            if current_node.right is None:
                current_node.right = EmployeeNode(employee_name)
                print(f"✅ {employee_name} added to the RIGHT of {manager_name}")
                return True
            print(
                f"❌ RIGHT side of {manager_name} is already occupied by {current_node.right.name}."
            )
            return False

        found_left = False
        found_right = False

        if current_node.left is not None:
            found_left = self.insert(
                manager_name,
                employee_name,
                side_clean,
                current_node.left,
                _is_root_call=False,
            )

        if not found_left and current_node.right is not None:
            found_right = self.insert(
                manager_name,
                employee_name,
                side_clean,
                current_node.right,
                _is_root_call=False,
            )

        if not found_left and not found_right:
            if _is_root_call:
                print(f"❌ Manager '{manager_name}' not found in the team directory.")
            return False

        return True

    def print_tree(self, node=None, level=0):
        """Recursively print the reporting structure with indentation by level."""
        if node is None:
            if level == 0:
                if self.root is None:
                    print("(Empty directory)")
                    return
                node = self.root
            else:
                return

        indent = "  " * level
        print(f"{indent}- {node.name}")
        self.print_tree(node.left, level + 1)
        self.print_tree(node.right, level + 1)


def company_directory():
    """Interactive CLI program for managing and viewing the team hierarchy."""
    directory = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")

        choice = input("Choose an option (1–4): ").strip()

        if choice == "1":
            lead_name = input("Enter team lead's name: ").strip()
            if not lead_name:
                print("❌ Team lead name cannot be empty.")
                continue
            directory.root = EmployeeNode(lead_name)
            print(f"✅ {lead_name} added as the team lead.")

        elif choice == "2":
            manager_name = input("Enter the manager's name: ").strip()
            employee_name = input("Enter the new employee's name: ").strip()
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ").strip()
            if not manager_name or not employee_name:
                print("❌ Both manager name and employee name are required.")
                continue
            directory.insert(manager_name, employee_name, side)

        elif choice == "3":
            print("\n🌳 Current Team Structure:")
            directory.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break

        else:
            print("❌ Invalid option. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    sample_tree = TeamTree()
    sample_tree.root = EmployeeNode("Jordan")
    sample_tree.insert("Jordan", "Taylor", "right")
    sample_tree.insert("Jordan", "Riley", "left")
    sample_tree.insert("Riley", "Dana", "right")
    sample_tree.insert("Riley", "Morgan", "left")
    print("\n🌳 Sample Team Structure:")
    sample_tree.print_tree()

    # Uncomment to run the interactive menu:
    # company_directory()


"""
Design Memo (221 words):
Recursive insertion in TeamTree starts at the top-level root (when
current_node is None) and compares the target manager_name against
current_node.name. If current_node matches manager_name, the method checks
whether the chosen side ("left" or "right") is empty; if available, it creates
and attaches a new EmployeeNode there, and if occupied, it prints a helpful
error message noting the side is already taken. Otherwise, it recursively calls
insert() on the left and right child nodes to search the rest of the hierarchy.

Finding the right spot presents a few subtle challenges: avoiding noisy or
premature "manager not found" error messages when an individual recursive
branch does not contain the target manager, handling a missing root cleanly, and
normalizing or validating side inputs ("left" or "right"). Tracking whether
insertion succeeded across recursive calls and reporting a missing manager only
when the top-level search finishes keeps error output clear and accurate.

In real-world systems, trees are preferable to flat lists or dictionaries
whenever data has explicit parent-child hierarchy, nested containment, or
structured traversal—such as file systems, DOM trees, organizational charts, and
routing or decision structures. While hash maps excel at flat O(1) key lookup,
they do not natively represent reporting lines or nested scopes without extra
reference tracking, making custom tree structures a natural fit when hierarchy
and traversal relationships are central to the problem.
"""
