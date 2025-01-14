import { Component, OnInit } from '@angular/core';
import { LeaveService } from 'src/app/_services/leave.service';
import { TokenService } from 'src/app/_services/token-storage.service';

@Component({
  selector: 'app-leave',
  templateUrl: './leave.component.html',
  styleUrls: ['./leave.component.css']
})
export class LeaveComponent implements OnInit {
  leaves: any[] = [];
  balance: any = {};
  form = {
    leaveType: 'ANNUAL',
    startDate: '',
    endDate: '',
    days: 1,
    reason: ''
  };
  message = '';

  constructor(private leaveService: LeaveService, private tokenService: TokenService) {}

  ngOnInit(): void {
    this.refresh();
  }

  private currentUserId(): string {
    try {
      return this.tokenService.decodeToken()?.id || '';
    } catch {
      return '';
    }
  }

  refresh(): void {
    this.leaveService.list().subscribe(data => this.leaves = data);
    const userId = this.currentUserId();
    if (userId) {
      this.leaveService.balance(userId).subscribe(data => this.balance = data);
    }
  }

  submit(): void {
    const employeeId = this.currentUserId();
    if (!employeeId) {
      this.message = 'Login required';
      return;
    }
    this.leaveService.create({ ...this.form, employeeId }).subscribe(
      (res: any) => {
        this.message = res.message;
        this.refresh();
      },
      err => this.message = err?.error?.message || 'Failed to submit leave'
    );
  }

  review(id: string, status: 'APPROVED' | 'REJECTED'): void {
    this.leaveService.review({
      id,
      status,
      reviewedBy: this.currentUserId()
    }).subscribe(() => this.refresh());
  }
}
