import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { AdminRoutingModule } from './admin-routing.module';
import { DashboardComponent } from './dashboard/dashboard.component';
import { AdminComponent } from './admin.component';
import { NavbarComponent } from '../shared/navbar/navbar.component';
import { SidebarComponent } from '../shared/sidebar/sidebar.component';
import { FooterComponent } from '../shared/footer/footer.component';
import { DepartmentComponent } from './masters/department/department.component';
import { EmployeeComponent } from './employee/employee.component';
import { AttendanceComponent } from './attendance/attendance.component';
import { LeaveComponent } from './leave/leave.component';
import { ShiftComponent } from './shift/shift.component';
import { HolidayComponent } from './holiday/holiday.component';
import { ReportsComponent } from './reports/reports.component';
import { TimesheetComponent } from './timesheet/timesheet.component';
import { NotificationsComponent } from './notifications/notifications.component';
import { SettingsComponent } from './settings/settings.component';


@NgModule({
  declarations: [
    AdminComponent,
    DashboardComponent,
    NavbarComponent,
    SidebarComponent,
    FooterComponent,
    DepartmentComponent,
    EmployeeComponent,
    AttendanceComponent,
    LeaveComponent,
    ShiftComponent,
    HolidayComponent,
    ReportsComponent,
    TimesheetComponent,
    NotificationsComponent,
    SettingsComponent,
  ],
  imports: [
    CommonModule,
    FormsModule,
    AdminRoutingModule
  ]
})
export class AdminModule { }
