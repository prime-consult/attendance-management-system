import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { environment } from 'src/environments/environment';

const baseUrl = environment.baseUrl;

@Injectable({ providedIn: 'root' })
export class NotificationService {
  constructor(private http: HttpClient) {}

  list(recipientId?: string, unreadOnly = false): Observable<any[]> {
    const params: any = {};
    if (recipientId) { params.recipientId = recipientId; }
    if (unreadOnly) { params.unreadOnly = 'true'; }
    return this.http.get(baseUrl + '/notification', { params }).pipe(map((res: any) => res.data || []));
  }

  markRead(id: string): Observable<any> {
    return this.http.put(baseUrl + '/notification', { id, isRead: true });
  }
}
