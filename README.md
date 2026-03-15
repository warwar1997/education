# Frappe Education Management System

An advanced, user-friendly Education Management System built on the Frappe Framework and ERPNext. This system is designed to streamline administrative and academic processes for educational institutions, now enhanced with Student Library and E-commerce capabilities.

## Key Features

- **Student & Teacher Management**: Comprehensive profiles, attendance tracking, and portal access.
- **Admission Management**: Streamlined student onboarding and application processing.
- **Academic Scheduling**: Overlap-protected course scheduling for instructors, rooms, and student groups.
- **Student Library (New)**:
  - Book catalog management with real-time availability tracking.
  - Membership management and borrowing limits.
  - Automated issue and return workflows.
- **Student Store (New)**:
  - Integrated e-commerce for school merchandise (Tee shirts, accessories, etc.).
  - Modern shopping cart experience for students.
  - Seamless integration with ERPNext Item management.
- **Assessment & Grading**: Flexible grading scales and comprehensive assessment results tracking.
- **Fee Management**: Automated fee structure and scheduling integrated with ERPNext accounting.

## Under the Hood

- **Frappe Framework**: Full-stack Python/JS web framework.
- **ERPNext**: Core ERP integration for accounting, inventory, and HR.
- **Frappe UI**: Modern Vue 3 based frontend for the Student Portal.

## Installation

1.  Set up a Frappe Bench environment.
2.  Install ERPNext: `bench get-app erpnext`.
3.  Install this app: `bench get-app https://github.com/warwar1997/education.git`.
4.  Create a new site and install both apps:
    ```bash
    bench new-site yoursite.test
    bench --site yoursite.test install-app erpnext
    bench --site yoursite.test install-app education
    ```

## Development

The frontend is located in the `frontend` directory and built with Vite.
To start the frontend development server:
```bash
cd frontend
yarn dev
```

---
Maintained by **Warwar**
