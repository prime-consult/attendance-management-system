import { Component, OnInit } from '@angular/core';
import { DepartmentService } from 'src/app/_services/department.service';

@Component({
  selector: 'app-department',
  templateUrl: './department.component.html',
  styleUrls: ['./department.component.css']
})
export class DepartmentComponent implements OnInit {
  departments: any[] = [];
  form = { name: '', code: '', description: '', managerEmail: '' };
  message = '';

  constructor(private departmentService: DepartmentService) {}

  ngOnInit(): void {
    this.refresh();
  }

  refresh(): void {
    this.departmentService.list().subscribe(data => this.departments = data);
  }

  create(): void {
    this.departmentService.create(this.form).subscribe(
      (res: any) => {
        this.message = res.message;
        this.form = { name: '', code: '', description: '', managerEmail: '' };
        this.refresh();
      },
      err => this.message = err?.error?.message || 'Failed to create department'
    );
  }

  remove(id: string): void {
    this.departmentService.remove(id).subscribe(() => this.refresh());
  }
}
