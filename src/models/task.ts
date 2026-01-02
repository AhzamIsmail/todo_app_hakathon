export interface Task {
  id: string;
  title: string;
  completed: boolean;
  dueDate?: string; // ISO string
  priority?: 'high' | 'medium' | 'low';
  tags?: string[];
  createdAt?: string; // ISO string
}

export type TaskFilter = {
  status: 'all' | 'active' | 'completed';
  priority: 'all' | 'high' | 'medium' | 'low';
  tag: string | 'all'; // specific tag or 'all'
  dueDate: 'all' | 'today' | 'week' | 'overdue';
};

export type SortOption = 'dueDate' | 'priority' | 'alphabetical' | 'creationDate';