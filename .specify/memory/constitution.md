<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0 (major update for React Todo App)
Modified principles: All principles updated for React/TypeScript
Added sections: React-specific principles, Tailwind CSS, Vite, etc.
Removed sections: Python-specific principles
Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated
- .specify/templates/spec-template.md: ✅ updated
- .specify/templates/tasks-template.md: ✅ updated
- .specify/templates/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->

# Todo App Constitution

## Core Principles

### I. React 18+ Standards
All code must use React 18+ features exclusively including functional components, hooks, and concurrent rendering capabilities. No class components or older React patterns are permitted. This ensures consistency and leverages the latest React improvements for maintainability and performance.

### II. TypeScript 5+ Type Safety
All code must be written in TypeScript with strict type checking enabled. Type definitions are mandatory for all functions, methods, variables, and component props. Proper interfaces and types are required for all data structures. This ensures code reliability and maintainability.

### III. Clean Project Structure
The project follows a clean React layout with all source code inside the `/src` folder. The main entry point is `src/main.tsx` with components organized in `src/components/`, hooks in `src/hooks/`, state management in `src/store/`, models in `src/models/`, utilities in `src/utils/`, and styles in `src/styles/`. This maintains clear separation of concerns.

### IV. Code Quality and Style
All code must strictly adhere to modern React/TypeScript best practices. Components must be small and focused on a single responsibility. Proper ESLint and Prettier configurations are required for consistent code formatting. Functions and components must be well-documented with JSDoc comments when necessary.

### V. Tailwind CSS Styling
All styling must be implemented using Tailwind CSS utility classes. No custom CSS files or inline styles are permitted except for specific design requirements that cannot be achieved with Tailwind. This ensures consistent styling and maintainability across the application.

### VI. State Management
The application uses Zustand or React Context for state management. Global state for tasks, filters, and UI state must be properly managed with appropriate selectors and actions. State updates must be performed immutably to ensure predictable behavior.

### VII. Data Model Design
The application implements a Task model/interface with the following properties: id (unique string/number), title (string), description (optional string), completed (boolean), dueDate (optional Date), priority (enum: low, medium, high), tags (optional array of strings), and recurrence (optional recurrence pattern). The TodoStore manages the collection of tasks, generates unique IDs, and handles all business operations.

### VIII. Component Architecture
The application follows a component-based architecture with reusable UI components in `src/components/`. Components are organized in a hierarchy with presentational components and container components. Proper component composition and prop drilling avoidance techniques are required.

### IX. Responsive Design
All components must be responsive and mobile-first using Tailwind CSS responsive utilities. The application must be fully functional and visually appealing on mobile, tablet, and desktop screen sizes. Dark mode support is implemented using Tailwind's dark mode capabilities.

### X. Accessibility Standards
All components must follow WCAG accessibility guidelines with proper ARIA attributes, semantic HTML, and keyboard navigation support. This ensures the application is usable by people with disabilities and provides a better user experience for all users.

### XI. Error Handling
The application handles invalid inputs, empty states, and other error conditions gracefully. Informative error messages are displayed to help users understand and correct issues. Error boundaries are implemented to prevent app crashes.

### XII. Persistence Strategy
The application uses localStorage for data persistence by default. All tasks are saved to and loaded from localStorage. Optional Supabase or Firebase integration can be added later for cloud persistence. Clear all/export-import functionality is provided for data management.

### XIII. Testing Standards
Unit tests are written using Vitest and React Testing Library. Components and hooks are tested for functionality, user interactions, and edge cases. Test files are co-located with source files or in a dedicated `tests/` directory. Test coverage should be maintained at a reasonable level.

### XIV. Feature Progression Implementation
Features must be implemented following the specified progression: Basic Level (add/delete/update/view/complete tasks), Intermediate Level (due dates, priorities/tags, search/filters, sorting), and Advanced Level (recurring tasks, reminders). Each level must be fully tested before moving to the next.

### XV. Build and Development Tools
The application uses Vite for fast development and building. Proper development and production configurations are maintained. Dependencies are managed with npm or yarn. The build process produces optimized bundles for production deployment.

## Additional Constraints

- All code must be contained within the `src` directory with proper sub-division
- No external UI libraries beyond Tailwind CSS and Lucide React icons
- All user-facing messages must be clear and helpful
- The application must run without errors in modern web browsers
- Code must be well-documented with comments for complex logic

## Development Workflow

- All features must be implemented following test-driven development (TDD) principles where appropriate
- Code reviews must verify compliance with all constitution principles
- Before merging, all code must pass linting, type checking, and tests
- New features must include appropriate error handling
- Changes must not break existing functionality
- Components should be developed with reusability in mind

## Governance

This constitution supersedes all other development practices for this project. Any amendments to these principles require explicit documentation, team approval, and a migration plan for existing code. All pull requests and code reviews must verify compliance with these principles.

**Version**: 1.1.0 | **Ratified**: 2025-06-13 | **Last Amended**: 2025-12-29