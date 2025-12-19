#!/usr/bin/env python
import argparse
from trash_cli.db import supabase


# ---------- TASK OPERATIONS ----------

def add_task(title, sub_tasks, project_id):
    data = {
        "title": title,
        "sub_tasks": sub_tasks,
        "status": "pending",
    }
    if project_id:
        data["project_id"] = project_id

    supabase.table("todos").insert(data).execute()
    print("Task added")


def list_tasks(project_id=None):
    q = supabase.table("todos").select("*").order("created_at", desc=True)
    if project_id:
        q = q.eq("project_id", project_id)

    res = q.execute()
    for t in res.data:
        print(f"{t['id']} | {t['title']} | status={t['status']} | project={t['project_id']}")
        for s in t["sub_tasks"] or []:
            print("   -", s)


def update_task(task_id, title, status, project_id):
    data = {}
    if title:
        data["title"] = title
    if status is not None:
        data["status"] = status
    if project_id is not None:
        data["project_id"] = project_id

    supabase.table("todos").update(data).eq("id", task_id).execute()
    print("Task updated")


def delete_task(task_id):
    supabase.table("todos").delete().eq("id", task_id).execute()
    print("Task deleted")


# ---------- SUBTASK OPERATIONS ----------

def add_subtask(task_id, subtask):
    todo = supabase.table("todos").select("sub_tasks").eq("id", task_id).single().execute()
    subs = todo.data["sub_tasks"] or []
    subs.append(subtask)

    supabase.table("todos").update({"sub_tasks": subs}).eq("id", task_id).execute()
    print("Subtask added")


def remove_subtask(task_id, subtask):
    todo = supabase.table("todos").select("sub_tasks").eq("id", task_id).single().execute()
    subs = todo.data["sub_tasks"] or []

    if subtask not in subs:
        print("Subtask not found")
        return

    subs.remove(subtask)
    supabase.table("todos").update({"sub_tasks": subs}).eq("id", task_id).execute()
    print("Subtask removed")


# ---------- CLI ----------

def main():
    parser = argparse.ArgumentParser("Todo CLI (Supabase)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # add
    p = sub.add_parser("add")
    p.add_argument("title")
    p.add_argument("-s", "--sub", nargs="*", default=[])
    p.add_argument("-p", "--project")

    # list
    p = sub.add_parser("list")
    p.add_argument("-p", "--project")

    # update
    p = sub.add_parser("update")
    p.add_argument("id", type=int)
    p.add_argument("--title")
    p.add_argument(
        "--status",
        choices=["pending", "done", "forgotten"]
    )
    p.add_argument("--project")

    # delete
    p = sub.add_parser("delete")
    p.add_argument("id", type=int)

    # subtask add
    p = sub.add_parser("add-sub")
    p.add_argument("id", type=int)
    p.add_argument("subtask")

    # subtask remove
    p = sub.add_parser("remove-sub")
    p.add_argument("id", type=int)
    p.add_argument("subtask")

    args = parser.parse_args()

    if args.cmd == "add":
        add_task(args.title, args.sub, args.project)

    elif args.cmd == "list":
        list_tasks(args.project)

    elif args.cmd == "update":
        update_task(args.id, args.title, args.status, args.project)

    elif args.cmd == "delete":
        delete_task(args.id)

    elif args.cmd == "add-sub":
        add_subtask(args.id, args.subtask)

    elif args.cmd == "remove-sub":
        remove_subtask(args.id, args.subtask)


if __name__ == "__main__":
    main()
