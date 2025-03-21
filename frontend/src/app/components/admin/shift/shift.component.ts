import { Component, OnInit } from '@angular/core';
import { ShiftService } from 'src/app/_services/shift.service';

@Component({
  selector: 'app-shift',
  templateUrl: './shift.component.html',
  styleUrls: ['./shift.component.css']
})
export class ShiftComponent implements OnInit {
  shifts: any[] = [];
  assignments: any[] = [];
  form = {
    name: '',
    code: '',
    startTime: '09:00',
    endTime: '18:00',
    graceMinutes: 15,
    breakMinutes: 60,
    isNightShift: false
  };
  message = '';

  constructor(private shiftService: ShiftService) {}

  ngOnInit(): void {
    this.refresh();
  }

  refresh(): void {
    this.shiftService.list().subscribe(data => this.shifts = data);
    this.shiftService.assignments().subscribe(data => this.assignments = data);
  }

  create(): void {
    this.shiftService.create(this.form).subscribe(
      (res: any) => {
        this.message = res.message;
        this.refresh();
      },
      err => this.message = err?.error?.message || 'Failed to create shift'
    );
  }
}
