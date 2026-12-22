import { Component, signal } from '@angular/core';
import { todos } from '../data/TodoRepo';
import { TodoItem} from '../data/TodoItem';
import { Todo } from './todo/todo';

@Component({
  imports: [Todo],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly title = signal('cw3-todos');
  todoList = signal<TodoItem[]>(todos);
}
