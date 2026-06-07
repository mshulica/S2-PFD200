import json
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# ── Data Layer ──────────────────────────────────────────────────────────────

DATA_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"tasks": [], "next_id": 1}

def save_tasks(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


# ── Main App ─────────────────────────────────────────────────────────────────

class TaskApp(tk.Tk):
    BG       = "#1e1e2e"
    SURFACE  = "#2a2a3e"
    ACCENT   = "#7c3aed"
    ACCENT2  = "#a855f7"
    TEXT     = "#e2e8f0"
    SUBTEXT  = "#94a3b8"
    GREEN    = "#22c55e"
    RED      = "#ef4444"
    YELLOW   = "#f59e0b"
    BLUE     = "#3b82f6"

    PRIORITY_COLOR = {"High": "#ef4444", "Medium": "#f59e0b", "Low": "#22c55e"}

    def __init__(self):
        super().__init__()
        self.title("Study Task Manager — Dragos Sima")
        self.geometry("980x660")
        self.configure(bg=self.BG)
        self.resizable(True, True)
        self.data = load_tasks()
        self._build_ui()
        self._refresh_table()

    # ── UI Construction ──────────────────────────────────────────────────────

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=self.ACCENT, pady=12)
        hdr.pack(fill="x")
        tk.Label(hdr, text="📚  Study Task Manager", font=("Segoe UI", 18, "bold"),
                 bg=self.ACCENT, fg="white").pack(side="left", padx=20)
        tk.Label(hdr, text="Dragos Sima  |  S2-PFD200", font=("Segoe UI", 10),
                 bg=self.ACCENT, fg="#ddd8fe").pack(side="right", padx=20)

        # Main layout
        main = tk.Frame(self, bg=self.BG)
        main.pack(fill="both", expand=True, padx=16, pady=12)

        # Left panel — form
        left = tk.Frame(main, bg=self.SURFACE, width=280, padx=16, pady=16)
        left.pack(side="left", fill="y", padx=(0, 12))
        left.pack_propagate(False)
        self._build_form(left)

        # Right panel — table + stats
        right = tk.Frame(main, bg=self.BG)
        right.pack(side="left", fill="both", expand=True)
        self._build_stats(right)
        self._build_table(right)
        self._build_action_bar(right)

    def _label(self, parent, text, small=False):
        tk.Label(parent, text=text,
                 font=("Segoe UI", 9 if small else 10, "bold" if not small else "normal"),
                 bg=self.SURFACE, fg=self.SUBTEXT if small else self.TEXT).pack(anchor="w", pady=(10, 2))

    def _entry(self, parent, var):
        e = tk.Entry(parent, textvariable=var, font=("Segoe UI", 10),
                     bg="#3b3b52", fg=self.TEXT, insertbackground=self.TEXT,
                     relief="flat", bd=0)
        e.pack(fill="x", ipady=6, pady=(0, 2))
        return e

    def _build_form(self, parent):
        tk.Label(parent, text="➕  Add New Task", font=("Segoe UI", 12, "bold"),
                 bg=self.SURFACE, fg=self.TEXT).pack(anchor="w", pady=(0, 10))

        self.v_title    = tk.StringVar()
        self.v_desc     = tk.StringVar()
        self.v_priority = tk.StringVar(value="Medium")
        self.v_deadline = tk.StringVar(value="2026-06-12")
        self.v_category = tk.StringVar(value="Computing")

        self._label(parent, "Title")
        self._entry(parent, self.v_title)

        self._label(parent, "Description")
        self._entry(parent, self.v_desc)

        self._label(parent, "Priority")
        pframe = tk.Frame(parent, bg=self.SURFACE)
        pframe.pack(fill="x", pady=(0, 2))
        for p, color in [("High", self.RED), ("Medium", self.YELLOW), ("Low", self.GREEN)]:
            tk.Radiobutton(pframe, text=p, variable=self.v_priority, value=p,
                           bg=self.SURFACE, fg=color, selectcolor=self.SURFACE,
                           activebackground=self.SURFACE, font=("Segoe UI", 10, "bold")).pack(side="left", padx=4)

        self._label(parent, "Deadline (YYYY-MM-DD)")
        self._entry(parent, self.v_deadline)

        self._label(parent, "Category")
        self._entry(parent, self.v_category)

        tk.Frame(parent, bg=self.SURFACE, height=12).pack()

        btn = tk.Button(parent, text="  Add Task  ", font=("Segoe UI", 11, "bold"),
                        bg=self.ACCENT, fg="white", relief="flat", cursor="hand2",
                        activebackground=self.ACCENT2, activeforeground="white",
                        command=self._add_task)
        btn.pack(fill="x", ipady=8)

        tk.Frame(parent, bg="#3b3b52", height=1).pack(fill="x", pady=16)

        # Filter
        tk.Label(parent, text="🔍  Filter", font=("Segoe UI", 11, "bold"),
                 bg=self.SURFACE, fg=self.TEXT).pack(anchor="w")
        self.v_filter = tk.StringVar(value="All")
        for opt in ["All", "Pending", "Completed", "High Priority"]:
            tk.Radiobutton(parent, text=opt, variable=self.v_filter, value=opt,
                           bg=self.SURFACE, fg=self.TEXT, selectcolor=self.SURFACE,
                           activebackground=self.SURFACE, font=("Segoe UI", 10),
                           command=self._refresh_table).pack(anchor="w")

    def _build_stats(self, parent):
        self.stats_frame = tk.Frame(parent, bg=self.SURFACE, pady=10, padx=14)
        self.stats_frame.pack(fill="x", pady=(0, 10))
        self.stat_labels = {}
        for key, icon, color in [
            ("total",     "📋 Total",     self.BLUE),
            ("pending",   "⏳ Pending",   self.YELLOW),
            ("completed", "✅ Done",      self.GREEN),
            ("high",      "🔴 High",      self.RED),
        ]:
            box = tk.Frame(self.stats_frame, bg="#3b3b52", padx=14, pady=8)
            box.pack(side="left", padx=6)
            tk.Label(box, text=icon, font=("Segoe UI", 9), bg="#3b3b52", fg=self.SUBTEXT).pack()
            lbl = tk.Label(box, text="0", font=("Segoe UI", 18, "bold"), bg="#3b3b52", fg=color)
            lbl.pack()
            self.stat_labels[key] = lbl

        self.progress_var = tk.DoubleVar()
        pb_frame = tk.Frame(self.stats_frame, bg=self.SURFACE, padx=10)
        pb_frame.pack(side="left", fill="x", expand=True, padx=10)
        tk.Label(pb_frame, text="Progress", font=("Segoe UI", 9), bg=self.SURFACE, fg=self.SUBTEXT).pack(anchor="w")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("green.Horizontal.TProgressbar", troughcolor="#3b3b52",
                        background=self.GREEN, thickness=18)
        self.pb = ttk.Progressbar(pb_frame, variable=self.progress_var, maximum=100,
                                  style="green.Horizontal.TProgressbar", length=200)
        self.pb.pack(fill="x", pady=4)
        self.pct_label = tk.Label(pb_frame, text="0%", font=("Segoe UI", 10, "bold"),
                                  bg=self.SURFACE, fg=self.GREEN)
        self.pct_label.pack(anchor="w")

    def _build_table(self, parent):
        cols = ("ID", "Title", "Priority", "Deadline", "Category", "Status")
        frame = tk.Frame(parent, bg=self.BG)
        frame.pack(fill="both", expand=True)

        style = ttk.Style()
        style.configure("Task.Treeview",
                        background=self.SURFACE, fieldbackground=self.SURFACE,
                        foreground=self.TEXT, rowheight=30,
                        font=("Segoe UI", 10))
        style.configure("Task.Treeview.Heading",
                        background=self.ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"), relief="flat")
        style.map("Task.Treeview", background=[("selected", self.ACCENT)])

        self.tree = ttk.Treeview(frame, columns=cols, show="headings",
                                 style="Task.Treeview", selectmode="browse")
        widths = {"ID": 40, "Title": 220, "Priority": 80, "Deadline": 100, "Category": 110, "Status": 90}
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=widths[c], anchor="center" if c != "Title" else "w")

        sb = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    def _build_action_bar(self, parent):
        bar = tk.Frame(parent, bg=self.BG, pady=8)
        bar.pack(fill="x")
        for text, color, cmd in [
            ("✅  Mark Complete", self.GREEN,  self._complete_task),
            ("🗑  Remove",        self.RED,    self._remove_task),
        ]:
            tk.Button(bar, text=text, font=("Segoe UI", 10, "bold"),
                      bg=color, fg="white", relief="flat", cursor="hand2",
                      activebackground=self.SURFACE, activeforeground="white",
                      command=cmd).pack(side="left", padx=6, ipady=6, ipadx=10)

        self.v_search = tk.StringVar()
        self.v_search.trace_add("write", lambda *_: self._refresh_table())
        tk.Label(bar, text="Search:", font=("Segoe UI", 10), bg=self.BG, fg=self.SUBTEXT).pack(side="left", padx=(20, 4))
        tk.Entry(bar, textvariable=self.v_search, font=("Segoe UI", 10),
                 bg="#3b3b52", fg=self.TEXT, insertbackground=self.TEXT,
                 relief="flat", width=20).pack(side="left", ipady=5)

    # ── Logic ────────────────────────────────────────────────────────────────

    def _add_task(self):
        title = self.v_title.get().strip()
        if not title:
            messagebox.showwarning("Missing Title", "Please enter a task title.")
            return
        task = {
            "id":         self.data["next_id"],
            "title":      title,
            "description": self.v_desc.get().strip(),
            "priority":   self.v_priority.get(),
            "deadline":   self.v_deadline.get().strip(),
            "category":   self.v_category.get().strip() or "General",
            "completed":  False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.data["tasks"].append(task)
        self.data["next_id"] += 1
        save_tasks(self.data)
        self.v_title.set("")
        self.v_desc.set("")
        self._refresh_table()

    def _complete_task(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Select a task", "Click on a task first.")
            return
        task_id = int(self.tree.item(sel[0])["values"][0])
        for t in self.data["tasks"]:
            if t["id"] == task_id:
                t["completed"] = True
        save_tasks(self.data)
        self._refresh_table()

    def _remove_task(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Select a task", "Click on a task first.")
            return
        task_id = int(self.tree.item(sel[0])["values"][0])
        if messagebox.askyesno("Confirm", "Remove this task?"):
            self.data["tasks"] = [t for t in self.data["tasks"] if t["id"] != task_id]
            save_tasks(self.data)
            self._refresh_table()

    def _refresh_table(self):
        self.tree.delete(*self.tree.get_children())
        kw = self.v_search.get().lower()
        filt = self.v_filter.get()
        prio_order = {"High": 0, "Medium": 1, "Low": 2}

        tasks = sorted(self.data["tasks"], key=lambda t: prio_order.get(t["priority"], 9))

        for t in tasks:
            if kw and kw not in t["title"].lower() and kw not in t.get("description", "").lower():
                continue
            if filt == "Pending"      and t["completed"]:             continue
            if filt == "Completed"    and not t["completed"]:         continue
            if filt == "High Priority" and t["priority"] != "High":   continue

            status = "✅ Done" if t["completed"] else "⏳ Pending"
            tag    = "done" if t["completed"] else t["priority"]
            self.tree.insert("", "end", values=(
                t["id"], t["title"], t["priority"],
                t["deadline"], t["category"], status
            ), tags=(tag,))

        self.tree.tag_configure("done",   foreground="#64748b")
        self.tree.tag_configure("High",   foreground=self.RED)
        self.tree.tag_configure("Medium", foreground=self.YELLOW)
        self.tree.tag_configure("Low",    foreground=self.GREEN)

        # Update stats
        all_t  = self.data["tasks"]
        total  = len(all_t)
        done   = sum(1 for t in all_t if t["completed"])
        pct    = (done / total * 100) if total else 0
        self.stat_labels["total"].config(text=str(total))
        self.stat_labels["pending"].config(text=str(total - done))
        self.stat_labels["completed"].config(text=str(done))
        self.stat_labels["high"].config(text=str(sum(1 for t in all_t if t["priority"] == "High" and not t["completed"])))
        self.progress_var.set(pct)
        self.pct_label.config(text=f"{pct:.0f}%")


if __name__ == "__main__":
    app = TaskApp()
    app.mainloop()
