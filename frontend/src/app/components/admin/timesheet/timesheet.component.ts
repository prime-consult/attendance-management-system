import { Component, OnInit } from '@angular/core';
import { ReportService } from 'src/app/_services/report.service';
import { TokenService } from 'src/app/_services/token-storage.service';

@Component({
  selector: 'app-timesheet',
  templateUrl: './timesheet.component.html',
  styleUrls: ['./timesheet.component.css']
})
export class TimesheetComponent implements OnInit {
  month = new Date().toISOString().slice(0, 7);
  timesheet: any = { entries: [] };
  message = '';

  constructor(private reportService: ReportService, private tokenService: TokenService) {}

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    let employeeId = '';
    try {
      employeeId = this.tokenService.decodeToken()?.id || '';
    } catch {
      employeeId = '';
    }
    if (!employeeId) {
      this.message = 'Login required to view timesheet';
      return;
    }
    this.reportService.timesheet(employeeId, this.month).subscribe(data => {
      this.timesheet = data;
      this.message = '';
    });
  }
}
