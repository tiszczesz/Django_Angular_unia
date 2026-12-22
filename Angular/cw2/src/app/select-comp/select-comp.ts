import { Component } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-select-comp',
  styleUrl: './select-comp.css',
  templateUrl: './select-comp.html',
})
export class SelectComp {
handleChange(event: Event) {
   console.log((event.target as HTMLSelectElement).value);
   this.selectContent = (event.target as HTMLSelectElement).value
}

  selectContent = "to jest content";
  divStyle = "color: red";
  options = ["#343478","#de3467","#34de67","#344","#ace","#87a778"];
}
