import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class ReportService {
  constructor(private http: HttpClient) {}

  attendance(fromDate?: string, toDate?: string): Observable<any> {
    const params: any = {};
    if (fromDate) { params.fromDate = fromDate; }
    if (toDate) { params.toDate = toDate; }
    return this.http.get(baseUrl + '/report/attendance', { params }).pipe(map((res: any) => res.data || {}));
  }

  timesheet(employeeId: string, month: string): Observable<any> {
    return this.http.get(baseUrl + '/report/timesheet', {
      params: { employeeId, month }
    }).pipe(map((res: any) => res.data || {}));
  }
}
