import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { First } from './first/first';
import { Circle } from './circle/circle';

@Component({
  imports: [First, Circle],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly title = signal('cw2');
  colors = ["#343478","#de3467","#34de67","#344","#ace","#87a778"];
}
