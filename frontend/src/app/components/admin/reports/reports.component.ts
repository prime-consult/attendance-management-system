import { Component, OnInit } from '@angular/core';
import { ReportService } from 'src/app/_services/report.service';

@Component({
  selector: 'app-reports',
  templateUrl: './reports.component.html',
  styleUrls: ['./reports.component.css']
})
export class ReportsComponent implements OnInit {
  report: any = { employees: [], statusBreakdown: {} };
  fromDate = '';
  toDate = '';

  constructor(private reportService: ReportService) {}

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.reportService.attendance(this.fromDate || undefined, this.toDate || undefined)
      .subscribe(data => this.report = data);
  }

  statusKeys(): string[] {
    return Object.keys(this.report.statusBreakdown || {});
  }
}
