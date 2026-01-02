# Requirements Checklist: Advanced Todo Features

## Functional Requirements

- [ ] **FR-001**: System MUST allow users to set due dates and times for tasks using the "due <id> <date>" command
  - [ ] Implement date parsing for strict format (YYYY-MM-DD [HH:MM])
  - [ ] Implement natural language date parsing ("tomorrow", "next friday", etc.)
  - [ ] Add due date to Task model
  - [ ] Create set_due_date method in TodoList
  - [ ] Add due command to interactive CLI

- [ ] **FR-002**: System MUST support natural language date parsing for common expressions like "tomorrow", "next friday", "in 3 days"
  - [ ] Implement parser for "today", "tomorrow", "yesterday"
  - [ ] Implement parser for "next <day>" (next monday, next friday, etc.)
  - [ ] Implement parser for relative dates ("in 3 days", "in 1 week")
  - [ ] Handle time components with natural language dates

- [ ] **FR-003**: System MUST display due dates in the task list view with appropriate formatting
  - [ ] Add Due Date column to list display
  - [ ] Format due dates consistently (e.g., "YYYY-MM-DD HH:MM" or "---")
  - [ ] Ensure column aligns properly with other columns

- [ ] **FR-004**: System MUST highlight overdue tasks with a clear indicator like **[OVERDUE]**
  - [ ] Implement overdue detection logic
  - [ ] Add overdue indicator to task display
  - [ ] Ensure overdue tasks are visually distinct

- [ ] **FR-005**: System MUST allow users to mark tasks as recurring with patterns: daily, weekly, monthly, yearly using the "recurring <id> <pattern>" command
  - [ ] Add recurrence field to Task model
  - [ ] Implement set_recurring method in TodoList
  - [ ] Add recurring command to interactive CLI
  - [ ] Validate recurrence patterns

- [ ] **FR-006**: System MUST automatically create a new instance of a recurring task when the original is marked complete
  - [ ] Modify complete_task method to handle recurring tasks
  - [ ] Implement logic to calculate next occurrence date
  - [ ] Create new task with updated due date based on recurrence pattern

- [ ] **FR-007**: System MUST display recurring tasks with a visual indicator like 🔄 or [R] in the task list
  - [ ] Add recurring indicator to task display
  - [ ] Ensure indicator is clear and concise

- [ ] **FR-008**: System MUST show a reminder banner on startup for tasks due today or overdue
  - [ ] Implement check_reminders method in TodoList
  - [ ] Add reminder banner to application startup
  - [ ] Format reminder messages appropriately

- [ ] **FR-009**: System MUST provide a "reminders" command to show current reminders at any time
  - [ ] Add reminders command to interactive CLI
  - [ ] Display formatted list of current reminders

- [ ] **FR-010**: System MUST maintain all existing functionality (interactive REPL, priorities, tags, search, filter, sort, clean table output)
  - [ ] Verify all existing commands still work
  - [ ] Verify search functionality still works with new fields
  - [ ] Verify filter functionality still works with new fields
  - [ ] Verify sort functionality still works with new fields
  - [ ] Verify table output remains clean and readable

- [ ] **FR-011**: System MUST store due dates and recurrence rules as part of the Task model
  - [ ] Update Task dataclass with due_date field
  - [ ] Update Task dataclass with recurrence field
  - [ ] Ensure proper initialization of new fields

- [ ] **FR-012**: System MUST use only Python standard library for date/time handling (datetime, dateutil if available via stdlib)
  - [ ] Use datetime module for date/time operations
  - [ ] Use timedelta for date arithmetic
  - [ ] Avoid external dependencies for date parsing

## User Stories

### User Story 1 - Set Due Dates for Tasks (Priority: P1)
- [ ] **Acceptance Scenario 1**: Given I have a task in the todo list, When I use the "due <id> <date>" command, Then the task should have a due date assigned and be displayed with the due date in the list
- [ ] **Acceptance Scenario 2**: Given I have a task with a due date, When the due date has passed, Then the task should be marked as overdue in the list
- [ ] **Acceptance Scenario 3**: Given I have a task with a due date, When I use natural language like "tomorrow" or "next friday", Then the system should correctly parse and set the due date

### User Story 2 - Create Recurring Tasks (Priority: P1)
- [ ] **Acceptance Scenario 1**: Given I have a task in the list, When I use the "recurring <id> <pattern>" command with patterns like daily, weekly, monthly, or yearly, Then the task should be marked as recurring and generate new instances when completed
- [ ] **Acceptance Scenario 2**: Given I have a recurring task, When I mark it as complete, Then a new instance of the task should be created with the next due date based on the recurrence pattern
- [ ] **Acceptance Scenario 3**: Given I have recurring tasks in the list, When I view the task list, Then recurring tasks should be visually distinguished with an indicator like 🔄 or [R]

### User Story 3 - Receive Console-Based Reminders (Priority: P2)
- [ ] **Acceptance Scenario 1**: Given I have tasks with due dates approaching or overdue, When I start the application, Then a reminder banner should be displayed showing these tasks
- [ ] **Acceptance Scenario 2**: Given I have tasks with due dates approaching or overdue, When I use the "reminders" command, Then the current reminders should be displayed
- [ ] **Acceptance Scenario 3**: Given I have no tasks with due dates approaching or overdue, When I start the application, Then no reminder banner should be displayed

### User Story 4 - Natural Language Date Parsing (Priority: P2)
- [ ] **Acceptance Scenario 1**: Given I have a task in the list, When I use natural language like "tomorrow" for the due date, Then the system should correctly set the due date to tomorrow
- [ ] **Acceptance Scenario 2**: Given I have a task in the list, When I use natural language like "next friday" for the due date, Then the system should correctly set the due date to the next Friday
- [ ] **Acceptance Scenario 3**: Given I have a task in the list, When I use natural language like "in 3 days" for the due date, Then the system should correctly set the due date to 3 days from today

## Success Criteria

- [ ] **SC-001**: Users can set due dates for tasks using both specific date formats and natural language expressions with 100% accuracy
- [ ] **SC-002**: When a recurring task is completed, a new instance is automatically created with the correct next due date based on the recurrence pattern (daily, weekly, monthly, yearly)
- [ ] **SC-003**: On application startup, users see a clear reminder banner showing all tasks due today or overdue within 2 seconds of startup
- [ ] **SC-004**: 95% of users can successfully create recurring tasks and set due dates without requiring documentation or assistance
- [ ] **SC-005**: All existing functionality continues to work without degradation after implementing the new features

## Implementation Phases

### Phase 1: Extend Task model with due_date and recurrence fields + import datetime
- [ ] Update Task dataclass with new fields
- [ ] Import necessary datetime modules
- [ ] Update __post_init__ method if needed

### Phase 2: Add date parsing and next occurrence calculation helpers
- [ ] Implement date parsing function
- [ ] Implement calculate_next_date helper function
- [ ] Test date parsing with various formats

### Phase 3: Implement set_due_date and set_recurring commands
- [ ] Add set_due_date method to TodoList
- [ ] Add set_recurring method to TodoList
- [ ] Test command functionality

### Phase 4: Modify complete_task to handle recurring instance creation
- [ ] Update complete_task method to handle recurring tasks
- [ ] Implement logic to create new task instances
- [ ] Test recurring task completion

### Phase 5: Implement reminder detection and banner printing on startup
- [ ] Add check_reminders method to TodoList
- [ ] Implement startup reminder banner
- [ ] Test reminder functionality

### Phase 6: Add 'reminders' command
- [ ] Add reminders command to interactive CLI
- [ ] Test command functionality

### Phase 7: Extend list table with Due column, recurring indicator, overdue marker
- [ ] Update list_tasks function to show due dates
- [ ] Add recurring indicator to display
- [ ] Add overdue marker to display
- [ ] Test updated display

### Phase 8: Update help menu documentation
- [ ] Add new commands to help text
- [ ] Test help command

### Phase 9: Error handling for invalid dates/rules
- [ ] Add validation for date formats
- [ ] Add validation for recurrence patterns
- [ ] Test error handling

### Phase 10: Final polish and integration verification
- [ ] Perform end-to-end testing
- [ ] Verify all existing functionality still works
- [ ] Test demo scenario