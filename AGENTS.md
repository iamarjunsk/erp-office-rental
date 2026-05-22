# Office Rental ERP — Agent Guide

## Project Overview

This is a full-stack **Office Rental ERP** web application for managing commercial properties, tenants, leases, billing, maintenance, assets, procurement, and space bookings. It serves as an admin dashboard for property managers, operations staff, finance teams, and facility managers.

The project follows a **decoupled architecture**:
- **Frontend**: Nuxt 3 (Vue 3 + TypeScript) running on `http://localhost:3000`
- **Backend**: Django 5 + Django REST Framework running on `http://localhost:8000`
- **Communication**: REST API calls from the frontend directly to the Django backend

## Technology Stack

### Frontend
- **Framework**: Nuxt 3.10+ (`nuxt.config.ts` uses `srcDir: "app/"`)
- **Language**: TypeScript (strict mode enabled)
- **Styling**: Tailwind CSS 3 with custom CSS variable-based theming (`app/assets/css/tailwind.css`)
- **State Management**: Pinia (`@pinia/nuxt`)
- **UI Primitives**: Radix Vue (`radix-vue`) + custom `ui/*` components (toast, toaster, toast-provider)
- **Icons**: `lucide-vue-next` via `nuxt-icon`
- **Utilities**: `date-fns`, `tailwind-merge`, `clsx`, `class-variance-authority`

### Backend
- **Framework**: Django 5.0 + Django REST Framework 3.15+
- **Authentication**: `djangorestframework-simplejwt` (JWT Bearer tokens)
- **Database**: SQLite (`backend/db.sqlite3`)
- **CORS**: `django-cors-headers` (allows `localhost:3000` and `localhost:3001`)
- **Other**: `django-filter`, `reportlab` (PDF generation), `Pillow` (images), `python-dotenv`

## Project Structure

```
/
├── app/                          # Nuxt frontend source (srcDir)
│   ├── assets/css/tailwind.css   # Global styles + CSS variables
│   ├── components/ui/            # Reusable UI primitives (toast, toaster, toast-provider)
│   ├── composables/              # Vue composables
│   │   ├── useAuth.ts            # Authentication state + API calls
│   │   └── use-toast.ts          # Toast notification system
│   ├── layouts/
│   │   ├── admin.vue             # Main ERP layout with sidebar + nav
│   │   └── blank.vue             # Auth pages layout
│   ├── middleware/
│   │   └── auth.ts               # Client-side auth route guard
│   ├── pages/
│   │   ├── login.vue             # Login page (with demo accounts)
│   │   ├── register.vue          # Registration page
│   │   ├── index.vue             # Redirects to /admin
│   │   └── admin/                # All ERP module pages
│   │       ├── index.vue         # Dashboard (static stats cards)
│   │       ├── properties/       # CRUD + detail + edit
│   │       ├── spaces/
│   │       ├── leases/
│   │       ├── companies/
│   │       ├── billing/
│   │       ├── maintenance/
│   │       ├── assets/
│   │       ├── procurement/      # Vendors, Requisitions, Purchase Orders
│   │       ├── bookings/         # Calendar + list view
│   │       ├── users/
│   │       └── reports/          # Dashboard stats + CSV export
│   ├── plugins/
│   │   └── auth.client.ts        # Client-side auth initialization plugin
│   └── app.vue                   # Root component (sets up token refresh interval)
├── server/                       # Nitro server routes (minimal usage)
│   └── api/                      # Few proxy endpoints + mock data
├── backend/                      # Django project
│   ├── config/                   # settings.py, urls.py, wsgi.py
│   ├── apps/                     # Django apps
│   │   ├── users/                # Custom User model, JWT auth endpoints
│   │   ├── properties/           # Commercial properties
│   │   ├── spaces/               # Office spaces within properties
│   │   ├── companies/            # Tenant organizations
│   │   ├── leases/               # Lease agreements
│   │   ├── billing/              # Invoices, payments, PDF generation
│   │   ├── maintenance/          # Maintenance tickets, tasks, comments
│   │   ├── assets/               # Asset tracking, categories, maintenance history
│   │   ├── procurement/          # Vendors, purchase requisitions, purchase orders
│   │   ├── bookings/             # Space reservations
│   │   └── reports/              # Dashboard stats, CSV export
│   ├── manage.py
│   └── requirements.txt
├── venv/                         # Python virtual environment
├── verification/                 # Playwright screenshots + verify_integration.py
├── package.json                  # Node dependencies
├── nuxt.config.ts                # Nuxt configuration
└── tailwind.config.ts            # Tailwind config (darkMode: "class")
```

## Build and Run Commands

### Prerequisites
- Python 3.12+
- Node.js 18+
- `venv` already exists at project root

### Backend

```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start Django dev server
python manage.py runserver 0.0.0.0:8000
```

### Frontend

```bash
# From project root
npm install

# Start Nuxt dev server
npm run dev          # http://localhost:3000

# Build for production
npm run build

# Generate static site
npm run generate
```

### Integration Verification

An automated Playwright script verifies core flows (Login → Bookings → Reports → Export):

```bash
# Ensure both frontend and backend are running first
pip install playwright
playwright install chromium
python verification/verify_integration.py
```

## Authentication Architecture

The app uses **JWT Bearer tokens** stored in `localStorage`:

1. **Login/Register** → Django `/api/users/login/` or `/api/users/register/` returns `access` + `refresh` tokens + user object.
2. **Storage** → `useAuth` composable persists tokens in `localStorage` and reactive state.
3. **API Calls** → Frontend sends `Authorization: Bearer <access>` header on every authenticated request.
4. **Token Refresh** → Automatic refresh every 50 minutes (access token lifetime is 1 hour). Plugin `auth.client.ts` initializes auth on app load. `app.vue` sets up the refresh interval.
5. **Middleware** → `middleware/auth.ts` guards protected routes client-side. It skips checks on SSR, initializes from `localStorage`, and redirects unauthenticated users to `/login`.
6. **Logout** → Clears tokens and redirects to `/login`.

### Demo Accounts

The login page (`/login`) provides quick-login buttons for testing:
- **Admin**: `admin@officeerp.com` / `admin123`
- **Manager**: `manager@officeerp.com` / `manager123`

### User Roles
- `super_admin` — Full access
- `admin` — Full access
- `manager` — Sidebar filtered by department(s)
- `staff` — Can see all navigation items

The `admin.vue` layout filters navigation items based on `user.role` and `user.departments`.

## API Conventions

### Backend (Django DRF)
- Each app has its own `urls.py` included under `/api/<app_name>/`
- Views use `ModelViewSet`, `generics.*`, or `APIView`
- Most list endpoints support `?search=` and `?ordering=` via DRF filters
- Some endpoints allow `?status=` query filtering
- Default permission: `IsAuthenticated`
- Auth endpoints (`/api/users/register/`, `/api/users/login/`) allow anyone
- Currency throughout the system is **INR** (Indian Rupees)

### Frontend Data Fetching
- Pages typically call the Django backend **directly** using `$fetch` or `useFetch` with hardcoded `http://localhost:8000/api/...` URLs
- The `useAuth` composable exports `authHeaders()` to attach the Bearer token
- Most authenticated `useFetch` calls set `server: false` to avoid SSR auth complications (localStorage is not available on server)
- Some Nitro server routes under `server/api/` exist but are limited; a few return mock data

Example pattern from pages:
```ts
const API_BASE = 'http://localhost:8000/api/properties'
const { data, refresh } = await useFetch(() => `${API_BASE}/?${params}`, {
  headers: authHeaders(),
  server: false,
})
```

## Code Style Guidelines

### Frontend
- **Vue SFCs**: Use `<script setup lang="ts">` everywhere
- **Templates**: Tailwind utility classes; no scoped CSS in most files
- **Naming**: kebab-case for files, PascalCase for components
- **Composables**: Named `useXxx.ts`, placed in `app/composables/`
- **Pages**: Use `definePageMeta({ layout: 'admin', middleware: ['auth'] })` for protected admin pages
- **Icons**: Use `<Icon name="lucide:icon-name" />` via `nuxt-icon`

### Backend
- **Python**: PEP 8 style, docstrings on classes
- **Models**: Each app defines its own models with `created_at` / `updated_at` timestamps
- **Serializers**: `ModelSerializer` preferred; nested serializers for related objects (e.g., `space_details`, `company_details`)
- **Views**: `ModelViewSet` for standard CRUD; `APIView` for custom actions (reports, exports)
- **URLs**: Each app exposes `urls.py` using Django `path()`
- **Query optimization**: Use `select_related` / `prefetch_related` where noted (N+1 prevention)

## Key Modules & Data Model

| Module | Models (Backend) | Purpose |
|--------|------------------|---------|
| **Users** | `User` (custom, email-based) | Auth, roles, departments |
| **Properties** | `Property` | Office buildings |
| **Spaces** | `Space` | Individual offices/desks within a property |
| **Companies** | `Company` | Tenant organizations |
| **Leases** | `Lease` | Rental agreements linking company + space |
| **Billing** | `Invoice`, `InvoiceItem`, `Payment` | Invoicing, GST, payments |
| **Maintenance** | `MaintenanceRequest`, `MaintenanceTask`, `MaintenanceComment`, `MaintenanceCategory` | Ticketing system |
| **Assets** | `Asset`, `AssetCategory`, `AssetMaintenance`, `AssetAssignmentHistory` | Equipment tracking |
| **Procurement** | `Vendor`, `PurchaseRequisition`, `PurchaseRequisitionItem`, `PurchaseOrder`, `PurchaseOrderItem` | Purchasing workflow |
| **Bookings** | `Booking` | Space reservations |
| **Reports** | (no models — aggregates data) | Dashboard stats, CSV export |

## Testing

- **Backend**: Django tests exist in `apps/properties/tests.py`, `apps/bookings/tests.py`, and `apps/reports/tests.py`. Run with `python manage.py test`.
- **Frontend**: No Jest/Vitest/Playwright unit tests in the frontend codebase itself.
- **Integration**: The `verification/verify_integration.py` Playwright script is the primary end-to-end testing mechanism. It automates a full user journey and saves screenshots to `verification/`.

## Security Considerations

- **JWT tokens** are stored in `localStorage` (not httpOnly cookies). XSS could expose tokens.
- **CORS** is configured for local development only (`localhost:3000`, `localhost:3001`).
- **DEBUG = True** by default in `config/settings.py`. Do not deploy with debug enabled.
- **SECRET_KEY** falls back to an insecure dev key if the env var is missing. Always set `DJANGO_SECRET_KEY` in production.
- **File uploads** (profile images) are served via Django static file handler in debug mode only.
- Some DRF viewsets use `permission_classes = [permissions.AllowAny]` (e.g., `PropertyViewSet`). Review permissions before production deployment.

## Notes for Agents

- When adding new frontend pages under `app/pages/admin/`, always set `layout: 'admin'` and `middleware: ['auth']` in `definePageMeta`.
- When adding new backend modules, create a new Django app under `backend/apps/`, add it to `INSTALLED_APPS` and `config/urls.py`, and follow the existing pattern of `models.py → serializers.py → views.py → urls.py`.
- The frontend expects DRF-style list responses: `{ count, results, next, previous }` or plain arrays. Some pages normalize both.
- Toast notifications are available via `const { toast, success, error, warning, info } = useToast()`.
- The `useAuth` composable is the single source of truth for auth state. Do not read `localStorage` directly elsewhere.
- Time zone is set to `Asia/Kolkata` on the backend.
- There is no Docker or CI/CD configuration in this project.
