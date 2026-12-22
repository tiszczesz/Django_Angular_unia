import { Component, input } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-circle',
  styleUrl: './circle.css',
  templateUrl: './circle.html',
})
export class Circle {
  color = input<string>()
}
