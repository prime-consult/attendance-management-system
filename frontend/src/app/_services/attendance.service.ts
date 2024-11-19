import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class AttendanceService {
  constructor(private http: HttpClient) {}

  list(params: any = {}): Observable<any[]> {
    return this.http.get(baseUrl + '/attendance', { params }).pipe(map((res: any) => res.data || []));
  }

  punch(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/attendance', payload);
  }

  summary(): Observable<any> {
    return this.http.get(baseUrl + '/attendance/summary').pipe(map((res: any) => res.data || {}));
  }
}
