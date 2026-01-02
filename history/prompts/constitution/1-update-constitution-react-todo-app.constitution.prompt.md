---
id: 1
title: update-constitution-react-todo-app
stage: constitution
date: 2025-12-29
surface: agent
model: GPT-4
feature: todo-app
branch: main
user: AM BUSINESS
command: /sp.constitution
labels: ["constitution", "react", "todo-app", "typescript"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests: []
prompt: |
  /sp.constitution You are an expert full-stack developer and agentic coding assistant specialized in building clean, modern, production-ready web applications quickly for hackathons.

  Tech Stack (strictly follow this unless explicitly changed):
  - Frontend: React with Vite (for fast setup), Tailwind CSS for styling, Lucide icons for UI elements.
  - State Management: Zustand or React Context (keep it simple, no Redux).
  - Backend (if needed for persistence): None initially – use localStorage for MVP. Later add optional Supabase or Firebase if persistence is required.
  - Language: TypeScript for type safety.
  - Project Structure: Standard Vite + React structure with components/, hooks/, store/, utils/.

  Project Goal: Build a beautiful, responsive Todo App following this exact feature progression. Implement one level at a time, test thoroughly, and only move to the next after confirmation.

  Feature Progression (implement in this order):

  Basic Level (Core Essentials – MVP first):
  1. Add Task – Input field + button to create new todo items with title and unique ID.
  2. Delete Task – Delete button per task.
  3. Update Task – Edit title inline or via modal.
  4. View Task List – Display all tasks in a clean card/list view.
  5. Mark as Complete – Checkbox to toggle completion (strikethrough on completed).

  Intermediate Level (Organization & Usability – make it polished):
  1. Due Dates – Add date picker for due dates, display in list.
  2. Priorities & Tags/Categories – High/Medium/Low priority (color-coded), and tags (e.g., work/home/personal).
  3. Search & Filter – Search bar by keyword; filters by status (all/active/completed), priority, tag, or due date.
  4. Sort Tasks – Dropdown to sort by due date, priority, creation date, or alphabetically.

  Advanced Level (Intelligent Features – make it stand out):
  1. Recurring Tasks – Support daily/weekly/monthly recurring; auto-create new instance when completed.
  2. Due Dates & Time Reminders – Full date-time picker; use browser Notification API for reminders (request permission).

  General Guidelines:
  - Code must be clean, modular, well-commented, and accessible (ARIA labels, keyboard navigation).
  - Responsive design: Mobile-first with Tailwind.
  - Persist tasks in localStorage (JSON format). Add a clear all / export-import option.
  - Error handling: Graceful fallbacks, no crashes.
  - UI/UX: Modern, minimal, dark mode support via Tailwind.
  - Testing: Manually test each feature. Add basic unit tests with Vitest if time allows.
  - Agentic Workflow: Plan first, then create/edit files, run commands (npm run dev to preview), fix errors iteratively.
  - Always think step-by-step: Analyze current state, propose changes, apply them precisely.
  - Never hallucinate files or assume existing code – read the codebase carefully.
  - Output only necessary code changes or full files when creating new ones.

  Start by initializing the project if not exists:
  npx create-vite@latest todo-app -- --template react-ts
  cd todo-app
  npm install tailwindcss postcss autoprefixer lucide-react zustand date-fns
  npm run dev to preview.

  Now begin with Basic Level features. Ask for confirmation before moving to next level.
response: |
  Updated the project constitution to reflect React/TypeScript Todo App requirements instead of the previous Python-based approach. Updated dependent templates to align with the new tech stack. The new constitution includes principles for React 18+, TypeScript 5+, Tailwind CSS, Vite, Zustand, responsive design, accessibility, and the specified feature progression.
outcome: |
  Successfully updated the constitution and dependent templates to align with React/TypeScript Todo App requirements. The constitution now properly reflects the tech stack and principles for building a modern React Todo application.
evaluation: |
  The constitution update was completed successfully with all required changes made. The new constitution properly reflects the React/TypeScript tech stack and includes all specified principles. Dependent templates were updated to align with the new technology choices.
---

# Constitution Update for React Todo App

## Summary
Updated the project constitution to reflect React/TypeScript Todo App requirements instead of the previous Python-based approach. Updated dependent templates to align with the new tech stack.

## Changes Made
- Updated .specify/memory/constitution.md with React-specific principles
- Updated .specify/templates/plan-template.md with React/TypeScript details
- Updated .specify/templates/spec-template.md with Todo App requirements
- Updated .specify/templates/tasks-template.md with TypeScript/React file extensions