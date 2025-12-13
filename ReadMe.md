
# Trash Collector CLI

A Supabase-backed Todo CLI built for my portfolio.
Supports full **CRUD** for tasks and sub-tasks and can be run **from anywhere in the terminal**.

---

## Features
- Create / Read / Update / Delete tasks
- Add & remove sub-tasks
- Optional `project_id` field for grouping tasks
- Supabase (PostgreSQL) backend
- Installable global CLI command (`trash`)

---

## 1. Setup (one-time)

### Create & activate venv
```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate    # Windows
```

### Install dependencies
```bash
pip install supabase python-dotenv
```

### Environment variables
```bash
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_service_role_key
```


---

## 2. Make it runnable from anywhere (IMPORTANT)

This project is installed as an **editable package** with a console entrypoint.

### Project structure
```
trash-collector-cli/
│
├── trash_cli/
│   ├── __init__.py
│   ├── cli.py
│   └── db.py
│
├── pyproject.toml
└── README.md
```

### Install globally (editable mode)
From the project root:

```bash
pip install -e .
```

This creates a global command:

```bash
trash
```

You can now run the CLI **from any directory**.

---

## 3. Usage

### Add task
```bash
trash add "Build portfolio" -s design deploy test -p portfolio
```

### List tasks
```bash
trash list
trash list -p portfolio
```

### Update task
```bash
trash update 1 --title "Deploy portfolio"
trash update 1 --done true
trash update 1 --project web
```

### Delete task
```bash
trash delete 1
```

### Add sub-task
```bash
trash add-sub 2 "write README"
```

### Remove sub-task
```bash
trash remove-sub 2 "write README"
```

---

## 4. Database Schema (Supabase)

```sql
CREATE TABLE todos (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  title TEXT NOT NULL,
  sub_tasks TEXT[],
  is_done BOOLEAN DEFAULT FALSE,
  project_id TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);
```

---

## 5. Security Notes
- Row Level Security enabled
- Public website uses **anon key (read-only)**
- CLI uses **service role key (full access)**

---

## Why this exists
Built to demonstrate:
- Clean Python CLI design
- PostgreSQL + Supabase integration
- Real-world tooling (argparse, editable installs)
- Portfolio-ready architecture

---
