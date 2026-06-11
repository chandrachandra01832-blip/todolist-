The program maintains a global list called tasks to store all tasks.

A menu is displayed with options to view, add, remove, mark complete, or exit.

The show_menu() function prints the available choices.

The view_tasks() function shows all tasks with numbering.

If no tasks exist, it informs the user that the list is empty.

The add_task() function lets the user input a new task.

Each new task is stored with a prefix [ ] to indicate it is incomplete.

The remove_task() function displays tasks and allows deletion by number.

It validates the input to avoid errors when removing tasks.

The mark_complete() function lets the user mark a task as done.

Completed tasks are updated with [✔] instead of [ ].

It prevents marking a task complete more than once.

Input validation ensures users enter valid numbers for removal or completion.

The program runs in a continuous loop until the user chooses to exit.

On exit, it prints a goodbye message and terminates the application.
