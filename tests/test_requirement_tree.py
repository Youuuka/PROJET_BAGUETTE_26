"""Requirement IDs must preserve every node without silently replacing one."""

import unittest

from infrastructure.stages.requirements.tree import RequirementTree


class RequirementTreeTests(unittest.TestCase):
    def test_duplicate_requirement_ids_are_rejected_across_the_tree(self):
        cases = {
            'siblings': {'id': 'ROOT', 'children': [
                {'id': 'REQ-1', 'name': 'Registration'},
                {'id': 'REQ-1', 'name': 'Login'},
            ]},
            'separate_branches': {'id': 'ROOT', 'children': [
                {'id': 'GROUP-A', 'children': [{'id': 'REQ-1'}]},
                {'id': 'GROUP-B', 'children': [{'id': 'REQ-1'}]},
            ]},
            'ancestor': {'id': 'REQ-1', 'children': [{'id': 'REQ-1'}]},
        }
        for label, root in cases.items():
            with self.subTest(case=label):
                with self.assertRaisesRegex(ValueError, 'Duplicate requirement ID: REQ-1'):
                    RequirementTree(root)

    def test_distinct_ids_preserve_requirements_and_traversal(self):
        tree = RequirementTree({'id': 'ROOT', 'children': [
            {'id': 'REQ-1', 'name': 'Registration'},
            {'id': 'REQ-2', 'name': 'Login'},
        ]})

        self.assertEqual(set(tree.requirements), {'ROOT', 'REQ-1', 'REQ-2'})
        self.assertEqual(tree.requirements['REQ-1']['name'], 'Registration')
        self.assertEqual(tree.requirements['REQ-2']['name'], 'Login')
        self.assertEqual(tree.children['ROOT'], ['REQ-1', 'REQ-2'])
        self.assertEqual(tree.leaves, ['REQ-1', 'REQ-2'])
        self.assertEqual(tree.postorder, ['REQ-1', 'REQ-2', 'ROOT'])
