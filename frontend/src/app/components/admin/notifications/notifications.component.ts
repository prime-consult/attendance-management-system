import { Component, OnInit } from '@angular/core';
import { NotificationService } from 'src/app/_services/notification.service';
import { TokenService } from 'src/app/_services/token-storage.service';

@Component({
  selector: 'app-notifications',
  templateUrl: './notifications.component.html',
  styleUrls: ['./notifications.component.css']
})
export class NotificationsComponent implements OnInit {
  notifications: any[] = [];

  constructor(
    private notificationService: NotificationService,
    private tokenService: TokenService
  ) {}

  ngOnInit(): void {
    this.refresh();
  }

  refresh(): void {
    let recipientId = '';
    try {
      recipientId = this.tokenService.decodeToken()?.id || '';
    } catch {
      recipientId = '';
    }
    this.notificationService.list(recipientId || undefined).subscribe(data => this.notifications = data);
  }

  markRead(id: string): void {
    this.notificationService.markRead(id).subscribe(() => this.refresh());
  }
}
