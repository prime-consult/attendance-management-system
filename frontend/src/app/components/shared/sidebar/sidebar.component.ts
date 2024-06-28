import { Component, OnInit } from '@angular/core';


export interface RouteInfo {
    path: string;
    title: string;
    icon: string;
    class: string;
}

export const ROUTES: RouteInfo[] = [
    { path: '/dashboard', title: 'Dashboard', icon: 'nc-bank', class: '' },
    { path: '/attendance', title: 'Attendance', icon: 'nc-watch-time', class: '' },
    { path: '/leave', title: 'Leave', icon: 'nc-calendar-60', class: '' },
    { path: '/shift', title: 'Shifts', icon: 'nc-time-alarm', class: '' },
    { path: '/holiday', title: 'Holidays', icon: 'nc-sun-fog-29', class: '' },
    { path: '/timesheet', title: 'Timesheet', icon: 'nc-paper', class: '' },
    { path: '/reports', title: 'Reports', icon: 'nc-chart-bar-32', class: '' },
    { path: '/employee', title: 'Employees', icon: 'nc-circle-10', class: '' },
    { path: '/department', title: 'Departments', icon: 'nc-tile-56', class: '' },
    { path: '/notifications', title: 'Notifications', icon: 'nc-bell-55', class: '' },
    { path: '/settings', title: 'Settings', icon: 'nc-settings-gear-65', class: '' },
];

@Component({
    selector: 'sidebar-cmp',
    templateUrl: 'sidebar.component.html',
})

export class SidebarComponent implements OnInit {
    public menuItems: RouteInfo[] = [];
    ngOnInit() {
        this.menuItems = ROUTES.filter(menuItem => menuItem);
    }
}
