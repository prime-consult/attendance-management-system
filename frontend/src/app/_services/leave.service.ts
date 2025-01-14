import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class LeaveService {
  constructor(private http: HttpClient) {}

  list(params: any = {}): Observable<any[]> {
    return this.http.get(baseUrl + '/leave', { params }).pipe(map((res: any) => res.data || []));
  }

  create(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/leave', payload);
  }

  review(payload: any): Observable<any> {
    return this.http.put(baseUrl + '/leave', payload);
  }

  balance(employeeId: string, year?: number): Observable<any> {
    const params: any = { employeeId };
    if (year) { params.year = year; }
    return this.http.get(baseUrl + '/leave/balance', { params }).pipe(map((res: any) => res.data || {}));
  }
}
