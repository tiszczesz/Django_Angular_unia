import { ComponentFixture, TestBed } from '@angular/core/testing';
import { SelectComp } from './select-comp';

describe('SelectComp', () => {
  let component: SelectComp;
  let fixture: ComponentFixture<SelectComp>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [SelectComp],
    }).compileComponents();

    fixture = TestBed.createComponent(SelectComp);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
