import { Component } from '@angular/core';
import { SelectComp } from '../select-comp/select-comp';

@Component({
  imports: [SelectComp],
  selector: 'app-square',
  styleUrl: './square.css',
  templateUrl: './square.html',
})
export class Square {
  handleClick(event: PointerEvent) {
    const red = Math.floor(Math.random() * 256);
    const green = Math.floor(Math.random() * 256);
    const blue = Math.floor(Math.random() * 256);
    (event.target as HTMLElement).style.backgroundColor = `rgb(${red},${green},${blue})`;
  }
}
