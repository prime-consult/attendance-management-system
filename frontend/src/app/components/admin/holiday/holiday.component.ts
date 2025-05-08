import { Component, OnInit } from '@angular/core';
import { HolidayService } from 'src/app/_services/holiday.service';

@Component({
  selector: 'app-holiday',
  templateUrl: './holiday.component.html',
  styleUrls: ['./holiday.component.css']
})
export class HolidayComponent implements OnInit {
  holidays: any[] = [];
  year = new Date().getFullYear();
  form = { name: '', date: '', region: 'GLOBAL', holidayType: 'PUBLIC', description: '' };
  message = '';

  constructor(private holidayService: HolidayService) {}

  ngOnInit(): void {
    this.refresh();
  }

  refresh(): void {
    this.holidayService.list(this.year).subscribe(data => this.holidays = data);
  }

  create(): void {
    this.holidayService.create(this.form).subscribe(
      (res: any) => {
        this.message = res.message;
        this.refresh();
      },
      err => this.message = err?.error?.message || 'Failed to add holiday'
    );
  }

  remove(id: string): void {
    this.holidayService.remove(id).subscribe(() => this.refresh());
  }
}
