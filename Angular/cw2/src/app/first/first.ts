import { Component } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-first',
  styleUrl: './first.css',
  templateUrl: './first.html',
})
export class First {
  firstInfo = "To jest informacja z komponentu first";
  actualDate = new Date();
}
