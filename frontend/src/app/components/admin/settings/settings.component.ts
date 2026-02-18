import { Component } from '@angular/core';

@Component({
  selector: 'app-settings',
  templateUrl: './settings.component.html',
  styleUrls: ['./settings.component.css']
})
export class SettingsComponent {
  org = {
    companyName: 'Prime Consult',
    timezone: 'UTC',
    workWeek: 'Mon-Fri',
    lateAfterMinutes: 15,
    allowRemotePunch: true,
    requireFaceVerification: false,
    defaultShift: 'General'
  };

  saved = false;

  save(): void {
    localStorage.setItem('atms.org.settings', JSON.stringify(this.org));
    this.saved = true;
  }
}
