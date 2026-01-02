import { create } from 'zustand';
import { Task, TaskFilter, SortOption } from '../models/task';

interface TodoStore {
  tasks: Task[];
  filter: TaskFilter;
  sortOption: SortOption;
  searchQuery: string;
  setTasks: (tasks: Task[]) => void;
  addTask: (task: Omit<Task, 'id'>) => void;
  updateTask: (id: string, updates: Partial<Task>) => void;
  deleteTask: (id: string) => void;
  setFilter: (filter: Partial<TaskFilter>) => void;
  setSortOption: (option: SortOption) => void;
  setSearchQuery: (query: string) => void;
}

export const useTodoStore = create<TodoStore>((set, get) => ({
  tasks: [],
  filter: {
    status: 'all',
    priority: 'all',
    tag: 'all',
    dueDate: 'all'
  },
  sortOption: 'dueDate',
  searchQuery: '',

  setTasks: (tasks) => set({ tasks }),

  addTask: (task) => {
    const newTask = {
      ...task,
      id: Date.now().toString(),
      createdAt: new Date().toISOString()
    };
    const { tasks } = get();
    set({ tasks: [...tasks, newTask] });
  },

  updateTask: (id, updates) => {
    const { tasks } = get();
    set({
      tasks: tasks.map(task => 
        task.id === id ? { ...task, ...updates } : task
      )
    });
  },

  deleteTask: (id) => {
    const { tasks } = get();
    set({ tasks: tasks.filter(task => task.id !== id) });
  },

  setFilter: (filter) => {
    const currentFilter = get().filter;
    set({ filter: { ...currentFilter, ...filter } });
  },

  setSortOption: (option) => set({ sortOption: option }),

  setSearchQuery: (query) => set({ searchQuery: query })
}));

// Context provider for backward compatibility if needed
import React, { createContext, useContext, ReactNode } from 'react';

const TodoContext = createContext<TodoStore | undefined>(undefined);

export const TodoProvider = ({ children }: { children: ReactNode }) => {
  const store = useTodoStore();
  return (
    <TodoContext.Provider value={store}>
      {children}
    </TodoContext.Provider>
  );
};

export const useTodoContext = () => {
  const context = useContext(TodoContext);
  if (context === undefined) {
    throw new Error('useTodoContext must be used within a TodoProvider');
  }
  return context;
};