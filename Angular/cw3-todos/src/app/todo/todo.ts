import { Component, input } from '@angular/core';
import { TodoItem } from '../../data/TodoItem';

@Component({
  imports: [],
  selector: 'app-todo',
  styleUrl: './todo.css',
  templateUrl: './todo.html',
})
export class Todo {
  todoElem = input<TodoItem>()
}
