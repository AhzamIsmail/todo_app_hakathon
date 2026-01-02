import React from 'react';
import { TodoProvider } from './store/TodoStore';
import { TodoApp } from './components/TodoApp';

function App() {
  return (
    <TodoProvider>
      <div className="App">
        <TodoApp />
      </div>
    </TodoProvider>
  );
}

export { App };