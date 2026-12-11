# Odoo Task Reminder (Odoo 18)

Two small Odoo 18 addons I built to practise the core of module development:
models and relations, list/form views, QWeb pages, controllers, security and
scheduled actions.

## Addons

### `task_reminder`

A standalone Odoo app for personal tasks.

- **Models:** `task.reminder` (deadline, completion, tags, offers),
  `personal.task` (priority, due date, owner), `task.tag`, `task.offer`
  (pending / accepted / rejected).
- **Reminders:** an `ir.cron` job runs every hour, finds open tasks due within
  the next hour, and writes a reminder to the server log.
- **Website page:** `/task_reminder/tasks` renders the task list with a QWeb
  template for signed-in users.

### `hustle_website`

Ports a static HTML landing template (Tooplate "Kool Form Pack") into Odoo
website routes: home, login, register, password reset, contact and 404.

## Run it

```bash
# Odoo 18 source or image, with this repo's addons on the path
odoo -c config/odoo.conf --addons-path=addons,<odoo>/addons -d tasks -i task_reminder
```

Then open **Task Reminder** from the Odoo apps menu.

## Known limitations

- `task_reminder` declares a `website=True` route but depends only on `base`.
  Install `website` too, or add it to `depends`.
- The website page lists every task with `sudo()`; scope it to the current user
  before using this anywhere real.
- Reminders go to the server log only; no email or activity is created yet.

## License

LGPL-3
