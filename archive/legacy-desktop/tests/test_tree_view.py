import unittest

from PyQt6.QtWidgets import QApplication, QTreeWidgetItem

from src.ui.views.tree_view import TreeView


class TestTreeView(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.application = QApplication.instance() or QApplication([])

    def test_asset_mutation_disables_expansion_until_finished(self):
        tree = TreeView()
        self.addCleanup(tree.close)

        tree.set_mutation_active(True)
        self.assertFalse(tree.itemsExpandable())

        tree.set_mutation_active(False)
        self.assertTrue(tree.itemsExpandable())

    def test_inline_rename_also_disables_expansion(self):
        tree = TreeView()
        self.addCleanup(tree.close)

        tree._set_rename_active(True)
        self.assertFalse(tree.itemsExpandable())

        tree._set_rename_active(False)
        self.assertTrue(tree.itemsExpandable())

    def test_expanded_state_cannot_be_changed_while_locked(self):
        tree = TreeView()
        self.addCleanup(tree.close)
        parent = QTreeWidgetItem(tree, ["Folder"])
        QTreeWidgetItem(parent, ["Case"])
        parent.setExpanded(True)

        tree.set_mutation_active(True)
        parent.setExpanded(False)

        self.assertTrue(parent.isExpanded())


if __name__ == "__main__":
    unittest.main()
