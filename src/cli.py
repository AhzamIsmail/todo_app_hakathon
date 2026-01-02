"""
Todo App - Command Line Interface Handler

This module handles both the argparse CLI commands and the interactive menu mode.
"""
import argparse
from typing import Optional
import sys
from pathlib import Path

# Add the src directory to the path to allow imports
sys.path.append(str(Path(__file__).parent))

from todo import TodoList


class CLIHandler:
    """
    Handles command line interface operations for the Todo app.

    This class manages both the argparse subcommands and the interactive menu mode.
    """

    def __init__(self, todo_list: TodoList):
        """
        Initialize the CLI handler with a TodoList instance.

        Args:
            todo_list: The TodoList instance to operate on
        """
        self.todo_list = todo_list