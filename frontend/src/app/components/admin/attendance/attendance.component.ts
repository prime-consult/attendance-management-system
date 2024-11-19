import { Component, OnInit } from '@angular/core';
import { AttendanceService } from 'src/app/_services/attendance.service';
import { TokenService } from 'src/app/_services/token-storage.service';

@Component({
  selector: 'app-attendance',
  templateUrl: './attendance.component.html',
  styleUrls: ['./attendance.component.css']
})
export class AttendanceComponent implements OnInit {
  records: any[] = [];
  summary: any = {};
  workMode = 'OFFICE';
  location = '';
  loading = false;
  message = '';

  constructor(
    private attendanceService: AttendanceService,
    private tokenService: TokenService
  ) {}

  ngOnInit(): void {
    this.refresh();
  }

  refresh(): void {
    this.attendanceService.list().subscribe(data => this.records = data);
    this.attendanceService.summary().subscribe(data => this.summary = data);
  }

  punch(action: 'CHECK_IN' | 'CHECK_OUT'): void {
    let userId = '';
    try {
      userId = this.tokenService.decodeToken()?.id || '';
    } catch (e) {
      userId = '';
    }
    if (!userId) {
      this.message = 'Please login again to punch attendance.';
      return;
    }
    this.loading = true;
    this.attendanceService.punch({
      employeeId: userId,
      action,
      workMode: this.workMode,
      location: this.location,
      faceVerified: false
    }).subscribe(
      (res: any) => {
        this.message = res.message || 'Success';
        this.loading = false;
        this.refresh();
      },
      (err) => {
        this.message = err?.error?.message || 'Unable to punch attendance';
        this.loading = false;
      }
    );
  }
}
