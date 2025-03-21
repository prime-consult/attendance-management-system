import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class ShiftService {
  constructor(private http: HttpClient) {}

  list(): Observable<any[]> {
    return this.http.get(baseUrl + '/shift').pipe(map((res: any) => res.data || []));
  }

  create(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/shift', payload);
  }

  assignments(employeeId?: string): Observable<any[]> {
    const params: any = {};
    if (employeeId) { params.employeeId = employeeId; }
    return this.http.get(baseUrl + '/shift/assignment', { params }).pipe(map((res: any) => res.data || []));
  }

  assign(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/shift/assignment', payload);
  }
}
