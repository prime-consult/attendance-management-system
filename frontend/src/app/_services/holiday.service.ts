import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class HolidayService {
  constructor(private http: HttpClient) {}

  list(year?: number): Observable<any[]> {
    const params: any = {};
    if (year) { params.year = year; }
    return this.http.get(baseUrl + '/holiday', { params }).pipe(map((res: any) => res.data || []));
  }

  create(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/holiday', payload);
  }

  remove(id: string): Observable<any> {
    return this.http.request('delete', baseUrl + '/holiday', { body: { id } });
  }
}
