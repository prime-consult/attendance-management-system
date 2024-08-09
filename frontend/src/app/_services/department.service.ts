import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class DepartmentService {
  constructor(private http: HttpClient) {}

  list(): Observable<any[]> {
    return this.http.get(baseUrl + '/department').pipe(map((res: any) => res.data || []));
  }

  create(payload: any): Observable<any> {
    return this.http.post(baseUrl + '/department', payload);
  }

  update(payload: any): Observable<any> {
    return this.http.put(baseUrl + '/department', payload);
  }

  remove(id: string): Observable<any> {
    return this.http.request('delete', baseUrl + '/department', { body: { id } });
  }
}
