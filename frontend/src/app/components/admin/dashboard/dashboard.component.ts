import { Component, OnInit } from '@angular/core';
import { AttendanceService } from 'src/app/_services/attendance.service';
import { LeaveService } from 'src/app/_services/leave.service';
import { EmployeeService } from 'src/app/_services/employee.service';
import { HolidayService } from 'src/app/_services/holiday.service';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  summary: any = {};
  employeeCount = 0;
  pendingLeaves = 0;
  upcomingHolidays: any[] = [];
  topics = [
    'Daily check-in / check-out with remote and office modes',
    'Leave requests with balance tracking',
    'Shift catalog and employee assignments',
    'Company holiday calendar',
    'Attendance analytics and timesheets',
    'In-app notifications for HR events'
  ];

  constructor(
    private attendanceService: AttendanceService,
    private leaveService: LeaveService,
    private employeeService: EmployeeService,
    private holidayService: HolidayService
  ) {}

  ngOnInit(): void {
    this.attendanceService.summary().subscribe(data => this.summary = data);
    this.employeeService.getEmployees().subscribe(data => this.employeeCount = data.length);
    this.leaveService.list({ status: 'PENDING' }).subscribe(data => this.pendingLeaves = data.length);
    this.holidayService.list(new Date().getFullYear()).subscribe(data => {
      const today = new Date().toISOString().slice(0, 10);
      this.upcomingHolidays = (data || []).filter((h: any) => h.date >= today).slice(0, 5);
    });
  }
}
