# UI component audit

| Source component | Purpose observed | Coupling / publication decision |
|---|---|---|
| `app/gui/main_window.py` — `MainWindow` | Tk root title, styles, notebook, page registration | Product branding and app structure; rewrite a generic notebook example. |
| `app/gui/calendar_page.py` — `CalendarPage` | Maintenance calendar, selection, edit/export workflows | Bound to categories, sites, maintenance schema; PRIVATE, do not copy. |
| `app/gui/client_site_page.py` — `ClientSitePage` | Client/site form, listing, deletion | Bound to product entities and DB methods; PRIVATE, do not copy. |
| `app/gui/jobcard_page.py` — `JobCardPage` | Job-card create/edit/close/list/export workflows | Contains domain workflow and product schema; PRIVATE, do not copy. |
| `app/gui/settings_dialog.py` — `SettingsDialog` | Product settings and configurable issue/category/technician lists | Product-specific configuration; PRIVATE, do not copy. |

Independent demonstrations in `examples/tkinter_demo.py` use a generic form,
validation helpers, standard message boxes, and fictional Treeview rows. They
were written for this portfolio and do not import the source UI.

