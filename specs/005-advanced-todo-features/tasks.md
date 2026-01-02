# Tasks: Advanced Todo Features - Recurring Tasks and Due Date Reminders

**Feature**: Advanced Todo Features - Recurring Tasks and Due Date Reminders
**Branch**: `005-advanced-todo-features`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)
**Created**: 2026-01-02

## Implementation Strategy

Implement the Advanced Level features (Recurring Tasks and Due Dates & Overdue Indicators) for the existing Todo console app. The approach follows the 10-phase plan from the implementation plan, with each user story implemented as a complete, independently testable increment. The implementation extends the existing Task and TodoList classes without breaking existing functionality.

## Dependencies

- User Story 2 (Create Recurring Tasks) depends on User Story 1 (Set Due Dates for Tasks) for the due date functionality
- User Story 3 (Receive Console-Based Reminders) depends on User Story 1 (Set Due Dates for Tasks) for due date tracking
- User Story 4 (Natural Language Date Parsing) is integrated into User Story 1 (Set Due Dates for Tasks)

## Parallel Execution Examples
- [P] Tasks T002-T004 can be executed in parallel after T001
- [P] Tasks T010-T012 can be executed in parallel after foundational tasks
- [P] Tasks T020-T022 can be executed in parallel after US1 tasks

---

## Phase 1: Setup
Initialize project structure and prepare for implementation of advanced features.

- [ ] T001 Create/update necessary imports in todo.py for datetime functionality
- [ ] T002 Create/update imports in main.py for datetime functionality
- [ ] T003 Verify existing functionality still works before making changes

---

## Phase 2: Foundational Tasks
Implement foundational changes that all user stories depend on.

- [ ] T004 [P] Extend Task dataclass with due_date and recurrence fields in src/todo.py
- [ ] T005 [P] Update Task __post_init__ method to handle new fields in src/todo.py
- [ ] T006 [P] Add date parsing helper function in src/todo.py
- [ ] T007 [P] Add next date calculation helper function in src/todo.py
- [ ] T008 [P] Add overdue detection helper function in src/todo.py
- [ ] T009 [P] Add due today detection helper function in src/todo.py

---

## Phase 3: User Story 1 - Set Due Dates for Tasks (Priority: P1)

As a user, I want to assign due dates and times to my tasks so that I can track deadlines and prioritize my work effectively.

**Independent Test**: Can be fully tested by setting due dates on tasks and verifying they appear in the task list with appropriate formatting and indicators.

- [ ] T010 [US1] Implement set_due_date method in TodoList class in src/todo.py
- [ ] T011 [US1] Add date validation in set_due_date method in src/todo.py
- [ ] T012 [US1] Add error handling for invalid date formats in src/todo.py
- [ ] T013 [US1] Implement 'due' command handler in main.py
- [ ] T014 [US1] Add 'due' command to interactive CLI parsing in main.py
- [ ] T015 [US1] Test setting due dates with strict format (YYYY-MM-DD)
- [ ] T016 [US1] Test setting due dates with time component (YYYY-MM-DD HH:MM)

---

## Phase 4: User Story 4 - Natural Language Date Parsing (Priority: P2)

As a user, I want to use natural language when setting due dates (like "tomorrow", "next friday", "in 3 days") so that I can quickly set dates without worrying about specific formats.

**Independent Test**: Can be fully tested by using natural language expressions when setting due dates and verifying they are correctly parsed and set.

- [ ] T017 [US4] Enhance date parsing function to handle "today" in src/todo.py
- [ ] T018 [US4] Enhance date parsing function to handle "tomorrow" and "yesterday" in src/todo.py
- [ ] T019 [US4] Enhance date parsing function to handle "next <day>" expressions in src/todo.py
- [ ] T020 [US4] [P] Enhance date parsing function to handle relative dates ("in X days") in src/todo.py
- [ ] T021 [US4] [P] Test natural language date parsing with "tomorrow" in src/todo.py
- [ ] T022 [US4] [P] Test natural language date parsing with "next friday" in src/todo.py
- [ ] T023 [US4] [P] Test natural language date parsing with "in 3 days" in src/todo.py

---

## Phase 5: User Story 2 - Create Recurring Tasks (Priority: P1)

As a user, I want to create recurring tasks that automatically generate new instances when completed so that I don't have to manually recreate routine tasks.

**Independent Test**: Can be fully tested by creating a recurring task, marking it complete, and verifying that a new instance is created with the appropriate recurrence pattern.

- [ ] T024 [US2] Implement set_recurring method in TodoList class in src/todo.py
- [ ] T025 [US2] Add recurrence validation in set_recurring method in src/todo.py
- [ ] T026 [US2] Add error handling for invalid recurrence patterns in src/todo.py
- [ ] T027 [US2] Modify complete_task method to handle recurring tasks in src/todo.py
- [ ] T028 [US2] Implement logic to create new task instance when recurring task is completed in src/todo.py
- [ ] T029 [US2] Add 'recurring' command handler in main.py
- [ ] T030 [US2] Add 'recurring' command to interactive CLI parsing in main.py
- [ ] T031 [US2] Test creating daily recurring tasks
- [ ] T032 [US2] Test creating weekly recurring tasks
- [ ] T033 [US2] Test creating monthly recurring tasks
- [ ] T034 [US2] Test creating yearly recurring tasks
- [ ] T035 [US2] Test turning off recurrence with 'off' pattern

---

## Phase 6: User Story 3 - Receive Console-Based Reminders (Priority: P2)

As a user, I want to receive reminders for tasks that are due soon or overdue when I start the application so that I don't miss important deadlines.

**Independent Test**: Can be fully tested by starting the application with tasks that have due dates and verifying that appropriate reminders are displayed.

- [ ] T036 [US3] Implement check_reminders method in TodoList class in src/todo.py
- [ ] T037 [US3] Add overdue task detection in check_reminders method in src/todo.py
- [ ] T038 [US3] Add due-today task detection in check_reminders method in src/todo.py
- [ ] T039 [US3] Implement 'reminders' command handler in main.py
- [ ] T040 [US3] Add 'reminders' command to interactive CLI parsing in main.py
- [ ] T041 [US3] Add reminder banner display on application startup in main.py
- [ ] T042 [US3] Format reminder messages appropriately in main.py
- [ ] T043 [US3] Test reminder banner display with overdue tasks
- [ ] T044 [US3] Test reminder banner display with due-today tasks
- [ ] T045 [US3] Test 'reminders' command output

---

## Phase 7: Display Enhancements
Update the display to show the new due date and recurrence information.

- [ ] T046 [P] Update list_tasks function to include Due Date column in src/main.py
- [ ] T047 [P] Add recurring indicator [R] to task display in src/main.py
- [ ] T048 [P] Add overdue indicator **[OVERDUE]** prefix to task display in src/main.py
- [ ] T049 [P] Ensure proper formatting and alignment of new columns in src/main.py
- [ ] T050 [P] Test updated task list display with various task types

---

## Phase 8: Integration and Help Updates
Update help documentation and ensure all features work together.

- [ ] T051 Update help text to include new commands in src/main.py
- [ ] T052 Add 'due' command to help documentation in src/main.py
- [ ] T053 Add 'recurring' command to help documentation in src/main.py
- [ ] T054 Add 'reminders' command to help documentation in src/main.py
- [ ] T055 Test help command shows all new commands correctly

---

## Phase 9: Error Handling and Validation
Implement comprehensive error handling for all new features.

- [ ] T056 Add validation for invalid date formats in due command
- [ ] T057 Add validation for invalid task IDs in due command
- [ ] T058 Add validation for invalid recurrence patterns in recurring command
- [ ] T059 Add validation for invalid task IDs in recurring command
- [ ] T060 Add error handling for edge cases in recurring task creation

---

## Phase 10: Polish & Cross-Cutting Concerns
Final verification and integration testing.

- [ ] T061 Verify all existing functionality still works after changes
- [ ] T062 Test search functionality with tasks containing due dates
- [ ] T063 Test filter functionality with tasks containing due dates
- [ ] T064 Test sort functionality with tasks containing due dates
- [ ] T065 Perform end-to-end demo test: create recurring task → complete → see new instance → set due date → restart app → see reminder
- [ ] T066 Verify type hints are correct in all modified files
- [ ] T067 Verify docstrings are present and accurate in all modified files
- [ ] T068 Run comprehensive test to ensure no existing functionality was broken
- [ ] T069 Update README with documentation for new features
- [ ] T070 Final verification that all requirements are met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for due date functionality
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 for due date tracking
- **User Story 4 (P4)**: Integrated into US1 - No separate dependency requirements

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently
