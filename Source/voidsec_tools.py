"""VoidSec Red & Blue Team Tools: offline-first Windows desktop companion."""
from __future__ import annotations
import csv, ctypes, hashlib, json, os, sys, webbrowser
from pathlib import Path
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk, filedialog, messagebox, simpledialog

BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
DATA = BASE / "Data" / "tools.json"
ICON = BASE / "assets" / "voidsec.ico"
LOGO = BASE / "assets" / "voidsec-tools-logo.png"
LOGO_UI = BASE / "assets" / "voidsec-tools-logo-ui.png"
FONT = BASE / "fonts" / "Vazirmatn[wght].ttf"
CHANNEL_URL = "https://t.me/VoidSec79"
BOT_URL = "https://t.me/VoidSec79_Bot"
APPDATA = Path(os.environ.get("APPDATA", Path.home())) / "VoidSec"
PREFS = APPDATA / "settings.json"

def norm(s):
    s = str(s).lower().replace("ي", "ی").replace("ك", "ک").replace("\u200c", " ").replace("\u200f", " ").replace("\u200e", " ")
    return " ".join(s.split())

class VoidSecApp:
    def __init__(self, root):
        self.root = root
        self.tools = json.loads(DATA.read_text(encoding="utf-8"))
        self.prefs = {"language":"fa", "theme":"dark", "reduce_motion":False, "favorites":[]}
        try: self.prefs.update(json.loads(PREFS.read_text(encoding="utf-8")))
        except (OSError, ValueError): pass
        self.page, self.team_filter, self.fav_only = "home", "all", False
        self.log_rows, self.log_headers, self.log_filtered = [], [], []
        self.colors = {}
        self.root.geometry("1120x720"); self.root.minsize(900, 600)
        self.root.title("VoidSec Toolkit")
        self.font_family = self._register_font()
        try: self.root.iconbitmap(str(ICON))
        except (tk.TclError, OSError): pass
        self.root.bind("<Control-k>", lambda e: (self.search.focus_set(), self.search.select_range(0, "end")))
        self._layout(); self._translate(); self._theme(); self.render()

    @property
    def fa(self): return self.prefs["language"] == "fa"
    def t(self, fa, en): return fa if self.fa else en
    def _register_font(self):
        if os.name == "nt" and FONT.is_file():
            try:
                ctypes.windll.gdi32.AddFontResourceExW(str(FONT), 0x10, None)
                if "Vazirmatn" in tkfont.families(self.root): return "Vazirmatn"
            except (AttributeError, OSError, tk.TclError): pass
        return "Segoe UI"
    def save(self):
        try:
            APPDATA.mkdir(parents=True, exist_ok=True)
            PREFS.write_text(json.dumps(self.prefs, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as e: messagebox.showerror(self.t("خطا", "Error"), str(e))

    def _layout(self):
        self.side = tk.Frame(self.root, width=188); self.side.pack(side="left", fill="y"); self.side.pack_propagate(False)
        self.logo = None
        try: self.logo = tk.PhotoImage(file=str(LOGO_UI)).subsample(2, 2)
        except (tk.TclError, OSError): pass
        if self.logo: tk.Label(self.side, image=self.logo).pack(padx=16, pady=(14, 5))
        self.brand = tk.Label(self.side, text="VoidSec Toolkit", font=(self.font_family, 15, "bold")); self.brand.pack(pady=(3, 10))
        self.brand_subtitle = tk.Label(self.side,text="RED & BLUE TEAM TOOLS",font=(self.font_family,7)); self.brand_subtitle.pack(pady=(0,12))
        self.nav = []
        for key in ("home", "red", "blue", "fav", "settings"):
            b = tk.Button(self.side, command=lambda k=key: self.navigate(k), anchor="e", padx=12, pady=8, relief="flat",font=(self.font_family,9))
            b.pack(fill="x", padx=8, pady=2); self.nav.append((key,b))
        self.sidefoot = tk.Label(self.side, text="OFFLINE · LOCAL", font=(self.font_family, 8)); self.sidefoot.pack(side="bottom", pady=10)
        self.community = tk.Frame(self.side); self.community.pack(side="bottom", fill="x", padx=8, pady=(0,5))
        self.channel_btn = tk.Button(self.community, command=lambda: webbrowser.open(CHANNEL_URL), relief="flat", font=(self.font_family,8), padx=6, pady=5)
        self.channel_btn.pack(fill="x", pady=2)
        self.bot_btn = tk.Button(self.community, command=lambda: webbrowser.open(BOT_URL), relief="flat", font=(self.font_family,8), padx=6, pady=5)
        self.bot_btn.pack(fill="x", pady=2)
        self.main = tk.Frame(self.root); self.main.pack(side="left", fill="both", expand=True, padx=18, pady=14)
        top = tk.Frame(self.main); top.pack(fill="x", pady=(0,8))
        self.title = tk.Label(top, font=(self.font_family, 18, "bold")); self.title.pack(side="left")
        self.theme_btn = tk.Button(top, command=self.toggle_theme, relief="flat", padx=12); self.theme_btn.pack(side="right", padx=4)
        self.lang_btn = tk.Button(top, command=self.toggle_language, relief="flat", padx=12); self.lang_btn.pack(side="right", padx=4)
        searchbar = tk.Frame(self.main); searchbar.pack(fill="x", pady=(0,8))
        self.search = tk.Entry(searchbar, font=(self.font_family, 10), relief="flat")
        self.search.pack(side="left", fill="x", expand=True, ipady=7, padx=4)
        self.search.bind("<KeyRelease>", lambda e: self.render())
        self.search.bind("<FocusIn>", self._search_focus)
        self.search.bind("<FocusOut>", self._search_blur)
        self.clear = tk.Button(searchbar, command=self.clear_filters, relief="flat"); self.clear.pack(side="right", padx=5)
        body = tk.Frame(self.main); body.pack(fill="both", expand=True)
        self.results_canvas = tk.Canvas(body, highlightthickness=0)
        self.scroll = ttk.Scrollbar(body, orient="vertical", command=self.results_canvas.yview)
        self.results = tk.Frame(self.results_canvas)
        self.results.bind("<Configure>", lambda e: self.results_canvas.configure(scrollregion=self.results_canvas.bbox("all")))
        self.results_canvas.create_window((0,0), window=self.results, anchor="nw", tags="resultframe")
        self.results_canvas.configure(yscrollcommand=self.scroll.set)
        self.results_canvas.pack(side="left", fill="both", expand=True); self.scroll.pack(side="right", fill="y")
        # Local tools live in their own dialog, not a permanent side rail.
        self.panel = tk.Frame(body, width=325); self.panel.pack_forget()
        self._local_tools()
        self.status = tk.Label(self.main, anchor="w", font=(self.font_family, 8)); self.status.pack(fill="x", pady=(7,0))

    def _local_tools(self):
        self.local_title = tk.Label(self.panel, font=(self.font_family, 12, "bold"), anchor="w"); self.local_title.pack(fill="x", padx=12, pady=(12,5))
        self.hash_desc = tk.Label(self.panel, wraplength=510, justify="left", anchor="w",font=(self.font_family,9)); self.hash_desc.pack(fill="x", padx=12, pady=4)
        self.hash_btn = tk.Button(self.panel, command=self.check_hash, relief="flat", pady=6,font=(self.font_family,9)); self.hash_btn.pack(fill="x", padx=10, pady=4)
        ttk.Separator(self.panel).pack(fill="x", padx=10, pady=7)
        self.log_desc = tk.Label(self.panel, wraplength=510, justify="left", anchor="w",font=(self.font_family,9)); self.log_desc.pack(fill="x", padx=12, pady=4)
        self.open_btn = tk.Button(self.panel, command=self.open_log, relief="flat", pady=6,font=(self.font_family,9)); self.open_btn.pack(fill="x", padx=10, pady=4)
        self.log_filter = tk.Entry(self.panel, relief="flat",font=(self.font_family,9)); self.log_filter.pack(fill="x", padx=10, pady=4, ipady=5)
        self.log_filter.bind("<KeyRelease>", lambda e: self.filter_log())
        self.log_count = tk.Label(self.panel, anchor="w",font=(self.font_family,8)); self.log_count.pack(fill="x", padx=10, pady=2)
        self.export_btn = tk.Button(self.panel, command=self.export_log, relief="flat",font=(self.font_family,9)); self.export_btn.pack(fill="x", padx=10, pady=4)
        self.tree = ttk.Treeview(self.panel, show="headings", height=9); self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        ttk.Separator(self.panel).pack(fill="x", padx=10, pady=6)
        self.about_title = tk.Label(self.panel, font=(self.font_family, 10, "bold"), anchor="w"); self.about_title.pack(fill="x", padx=12)
        self.about = tk.Label(self.panel, wraplength=510, justify="left", anchor="w",font=(self.font_family,8)); self.about.pack(fill="x", padx=12, pady=(3,10))

    def _translate(self):
        self.root.tk.call("tk", "scaling", 1.0)
        nav={"home":self.t("خانه","Home"),"red":self.t("ابزارهای تیم قرمز","Red Team Tools"),"blue":self.t("ابزارهای تیم آبی","Blue Team Tools"),"fav":self.t("علاقه‌مندی‌ها","Favorites"),"settings":self.t("تنظیمات","Settings")}
        for key,b in self.nav: b.configure(text=nav[key], anchor="e" if self.fa else "w")
        self.lang_btn.configure(text="English" if self.fa else "فارسی")
        self.channel_btn.configure(text=self.t("کانال تلگرام","Telegram channel"))
        self.bot_btn.configure(text=self.t("ربات تلگرام","Telegram bot"))
        self.theme_btn.configure(text=self.t("روشن","Light") if self.prefs["theme"]=="dark" else self.t("تاریک","Dark"))
        self.clear.configure(text=self.t("پاک‌کردن","Clear"))
        self.search.configure(justify="right" if self.fa else "left")
        placeholders=("جست‌وجو در نام، توضیح و برچسب…  (Ctrl+K)","Search names, descriptions and tags…  (Ctrl+K)")
        if not self.search.get() or self.search.get() in placeholders:
            self.search.delete(0,"end"); self.search.insert(0,self.t(*placeholders)); self.search.configure(fg="#8b909a")
        self.local_title.configure(text=self.t("ابزارهای دفاعی محلی","Local defensive tools"))
        self.hash_desc.configure(text=self.t("SHA-256 فایل انتخابی را محلی محاسبه و با هش مرجع مقایسه کن.","Calculate a selected file's SHA-256 locally and compare with a reference."))
        self.hash_btn.configure(text=self.t("انتخاب فایل و محاسبه هش","Choose file and calculate hash"))
        self.log_desc.configure(text=self.t("نمایش و فیلتر فایل CSV/JSON انتخابی؛ داده‌ها روی دستگاه می‌مانند.","View and filter a selected CSV/JSON file; data stays on this device."))
        self.open_btn.configure(text=self.t("بازکردن لاگ محلی","Open local log")); self.export_btn.configure(text=self.t("خروجی ردیف‌های فیلترشده","Export filtered rows"))
        self.log_filter.configure(justify="right" if self.fa else "left")
        self.about_title.configure(text=self.t("دربارهٔ VoidSec","About VoidSec"))
        self.about.configure(text=self.t("مرجع آموزشی و ابزارهای دفاعی محلی. فایل‌ها پردازش یا ارسال اینترنتی نمی‌شوند.","Educational references and local defensive tools. Files are not uploaded or sent online."))
        self.status.configure(text=self.t("آفلاین • پردازش محلی • لینک رسمی فقط با کلیک باز می‌شود","Offline • local processing • official links open only when clicked"))
        self.title.configure(anchor="e" if self.fa else "w")
        self.title.pack_configure(side="right" if self.fa else "left")
        self.side.pack_configure(side="right" if self.fa else "left")
        self.main.pack_configure(side="left" if self.fa else "right")

    def _theme(self):
        dark=self.prefs["theme"]=="dark"
        self.colors={"bg":"#08090B" if dark else "#F3F5F8","panel":"#14171D" if dark else "#FFFFFF","side":"#0D0F13" if dark else "#E8EBF0","fg":"#F2F4F8" if dark else "#20242B","field":"#1C2028" if dark else "#E4E7EC","muted":"#9AA3B2" if dark else "#586273","red":"#ef4852","blue":"#3c82ed"}
        self.root.configure(bg=self.colors["bg"])
        for frame in (self.side,self.main,self.panel): frame.configure(bg=self.colors["side"] if frame is self.side else self.colors["bg"] if frame is self.main else self.colors["panel"])
        style=ttk.Style(self.root)
        try: style.theme_use("clam")
        except tk.TclError: pass
        style.configure("Treeview",background=self.colors["field"],fieldbackground=self.colors["field"],foreground=self.colors["fg"],rowheight=24)
        style.configure("Treeview.Heading",background=self.colors["panel"],foreground=self.colors["fg"])
        for w in self.root.winfo_children(): self._paint(w)
        self.results_canvas.configure(bg=self.colors["bg"]); self.results.configure(bg=self.colors["bg"])
    def _paint(self,w):
        try:
            if isinstance(w,tk.Button): w.configure(bg=self.colors["field"],fg=self.colors["fg"],activebackground="#354052",activeforeground=self.colors["fg"],font=(self.font_family,9))
            elif isinstance(w,tk.Entry): w.configure(bg=self.colors["field"],fg=self.colors["fg"],insertbackground=self.colors["fg"])
            elif isinstance(w,tk.Label): w.configure(bg=w.master.cget("bg"),fg=self.colors["fg"])
            elif isinstance(w,tk.Frame): w.configure(bg=self.colors["side"] if w is self.side else self.colors["bg"] if w is self.main else self.colors["panel"] if w is self.panel else self.colors["bg"])
        except tk.TclError: pass
        for c in w.winfo_children(): self._paint(c)

    def _query(self):
        q=self.search.get()
        placeholder=self.t("جست‌وجو در نام، توضیح و برچسب…  (Ctrl+K)","Search names, descriptions and tags…  (Ctrl+K)")
        return "" if q==placeholder else norm(q)
    def _search_focus(self, _event=None):
        placeholder=self.t("جست‌وجو در نام، توضیح و برچسب…  (Ctrl+K)","Search names, descriptions and tags…  (Ctrl+K)")
        if self.search.get()==placeholder:
            self.search.delete(0,"end"); self.search.configure(fg=self.colors["fg"])
    def _search_blur(self, _event=None):
        if not self.search.get():
            placeholder=self.t("جست‌وجو در نام، توضیح و برچسب…  (Ctrl+K)","Search names, descriptions and tags…  (Ctrl+K)")
            self.search.insert(0,placeholder); self.search.configure(fg="#8b909a")
    def navigate(self,key):
        self.page=key; self.team_filter="all"; self.fav_only=(key=="fav"); self.render()
    def toggle_language(self): self.prefs["language"]="en" if self.fa else "fa"; self.save(); self._translate(); self.render()
    def toggle_theme(self): self.prefs["theme"]="light" if self.prefs["theme"]=="dark" else "dark"; self.save(); self._translate(); self._theme(); self.render()
    def clear_filters(self):
        self.search.delete(0,"end"); self.search.configure(fg=self.colors["fg"]); self.team_filter="all"; self.fav_only=False; self.render()
    def render(self):
        for w in self.results.winfo_children(): w.destroy()
        self.title.configure(text={"home":self.t("خانه","Home"),"red":self.t("ابزارهای تیم قرمز","Red Team Tools"),"blue":self.t("ابزارهای تیم آبی","Blue Team Tools"),"fav":self.t("علاقه‌مندی‌ها","Favorites"),"settings":self.t("تنظیمات","Settings")}[self.page])
        accent=self.colors["red"] if self.page=="red" else self.colors["blue"] if self.page=="blue" else self.colors["fg"]
        self.title.configure(fg=accent)
        for key,b in self.nav:
            active=key==self.page
            b.configure(bg=accent if active and self.page in ("red","blue") else self.colors["field"] if active else self.colors["side"],fg="#FFFFFF" if active and self.page in ("red","blue") else self.colors["fg"])
        if self.page=="settings": self.settings_view(); return
        if self.page=="home" and not self._query(): self.home_view(); return
        bar=tk.Frame(self.results,bg=self.colors["bg"]); bar.pack(fill="x",pady=(0,9))
        for key,label in (("all",self.t("همه","All")),("red",self.t("قرمز","Red")),("blue",self.t("آبی","Blue"))):
            tk.Button(bar,text=label,command=lambda x=key:self.set_team(x),relief="flat",padx=9,pady=5).pack(side="left",padx=2)
        fav_label=self.t("فقط علاقه‌مندی‌ها","Favorites only")
        tk.Button(bar,text=("✓ " if self.fav_only else "")+fav_label,command=self.toggle_fav_filter,relief="flat",padx=9,pady=5).pack(side="left",padx=2)
        if self.page=="blue":
            tk.Button(self.results,text=self.t("ابزارهای محلی دفاعی  ·  SHA-256 و لاگ","Local defensive tools  ·  SHA-256 and logs"),command=self.open_local_tools,relief="flat",padx=14,pady=9,bg=self.colors["blue"],fg="#FFFFFF").pack(anchor="w",pady=(0,8))
        favs=set(self.prefs.get("favorites",[])); q=self._query()
        found=[]
        for item in self.tools:
            if self.page in ("red","blue") and item["team"]!=self.page: continue
            if self.team_filter!="all" and item["team"]!=self.team_filter: continue
            if self.fav_only and item["id"] not in favs: continue
            hay=norm(" ".join([item.get("nameFa",""),item.get("nameEn",""),item.get("descriptionFa",""),item.get("descriptionEn",""),item.get("category","")," ".join(item.get("tags",[]))]))
            if q and q not in hay: continue
            found.append(item)
        if not found:
            tk.Label(self.results,text=self.t("نتیجه‌ای پیدا نشد","No results found"),font=(self.font_family,14,"bold"),bg=self.colors["bg"],fg=self.colors["fg"]).pack(anchor="w",pady=(22,6))
            tk.Label(self.results,text=self.t("عبارت جست‌وجو یا فیلترها را تغییر دهید.","Try another search or clear the filters."),bg=self.colors["bg"],fg=self.colors["muted"]).pack(anchor="w")
            tk.Button(self.results,text=self.t("پاک‌کردن فیلترها","Clear filters"),command=self.clear_filters).pack(anchor="w",pady=12); return
        for item in found: self.card(item)
    def set_team(self,key): self.team_filter=key; self.render()
    def toggle_fav_filter(self): self.fav_only=not self.fav_only; self.render()
    def home_view(self):
        align="e" if self.fa else "w"; justify="right" if self.fa else "left"
        tk.Label(self.results,text=self.t("مرجع امنیت و ابزارهای دفاعی محلی","Security references and local defensive tools"),font=(self.font_family,14,"bold"),bg=self.colors["bg"],fg=self.colors["fg"],wraplength=760,justify=justify).pack(anchor=align,pady=(12,6))
        tk.Label(self.results,text=self.t("جست‌وجوی سراسری با Ctrl+K؛ ابزارهای قرمز آموزشی‌اند و قابلیت تهاجمی ندارند.","Global search with Ctrl+K. Red Team entries are educational references; no attack actions are included."),font=(self.font_family,9),bg=self.colors["bg"],fg=self.colors["muted"],wraplength=760,justify=justify).pack(anchor=align,pady=(0,10))
        row=tk.Frame(self.results,bg=self.colors["bg"]);row.pack(anchor="w")
        for label,key in ((self.t("بخش قرمز","Red Team"),"red"),(self.t("بخش آبی","Blue Team"),"blue"),(self.t("علاقه‌مندی‌ها","Favorites"),"fav")):
            tk.Button(row,text=label,command=lambda k=key:self.navigate(k),padx=12,pady=7).pack(side="left",padx=3)
        favorite_ids=set(self.prefs.get("favorites",[])); favorites=[x for x in self.tools if x["id"] in favorite_ids]
        if favorites:
            tk.Label(self.results,text=self.t("نشان‌شده‌ها","Favorites"),font=(self.font_family,12,"bold"),bg=self.colors["bg"],fg=self.colors["fg"]).pack(anchor=align,pady=(18,4))
            for item in favorites: self.card(item)
    def card(self,item):
        c=self.colors; team=item["team"]; accent=c[team]; card=tk.Frame(self.results,bg=c["panel"],highlightbackground=accent,highlightthickness=1);card.pack(fill="x",pady=4,padx=2)
        top=tk.Frame(card,bg=c["panel"]);top.pack(fill="x",padx=11,pady=(8,2))
        name=item["nameFa"] if self.fa else item["nameEn"]
        tk.Label(top,text=name,font=(self.font_family,11,"bold"),bg=c["panel"],fg=c["fg"]).pack(side="right" if self.fa else "left",anchor="e" if self.fa else "w")
        is_fav=item["id"] in self.prefs.get("favorites",[])
        fav=tk.Button(top,text=self.t("نشان‌شده" if is_fav else "نشان","Saved" if is_fav else "Save"),command=lambda i=item["id"]:self.favorite(i),relief="flat",padx=7,pady=3,font=(self.font_family,8));fav.pack(side="left" if self.fa else "right")
        badge=self.t("تیم قرمز","RED TEAM") if team=="red" else self.t("تیم آبی","BLUE TEAM")
        tk.Label(card,text=badge+"   ·   "+item["category"],font=(self.font_family,8),bg=c["panel"],fg=accent,anchor="e" if self.fa else "w").pack(fill="x",padx=11)
        desc=item["descriptionFa"] if self.fa else item["descriptionEn"]
        tk.Label(card,text=desc,font=(self.font_family,9),bg=c["panel"],fg=c["fg"],wraplength=760,justify="right" if self.fa else "left",anchor="e" if self.fa else "w").pack(fill="x",padx=11,pady=(4,6))
        details=tk.Frame(card,bg=c["panel"])
        def toggle():
            if details.winfo_manager(): details.pack_forget(); return
            usage=item["useFa"] if self.fa else item["useEn"]; req=item["requirementsFa"] if self.fa else item["requirementsEn"]
            tk.Label(details,text=self.t("کاربرد: ","Use: ")+usage,bg=c["panel"],fg=c["fg"],wraplength=590,justify="left").pack(anchor="w",pady=3)
            tk.Label(details,text=self.t("پیش‌نیازها: ","Requirements: ")+req,bg=c["panel"],fg=c["fg"],wraplength=590,justify="left").pack(anchor="w",pady=3)
            if item.get("url"):
                tk.Button(details,text=self.t("مستندات رسمی","Official documentation"),command=lambda u=item["url"]:webbrowser.open(u),relief="flat").pack(anchor="w",pady=3)
            details.pack(fill="x",padx=14,pady=(2,10))
        tk.Button(card,text=self.t("جزئیات","Details"),command=toggle,relief="flat",font=(self.font_family,8),padx=7,pady=3).pack(anchor="w",padx=8,pady=(0,6))
    def favorite(self,key):
        f=self.prefs.setdefault("favorites",[])
        if key in f: f.remove(key)
        else: f.append(key)
        self.save(); self.render()
    def settings_view(self):
        tk.Label(self.results,text=self.t("شخصی‌سازی","Personalization"),font=(self.font_family,14,"bold"),bg=self.colors["bg"],fg=self.colors["fg"]).pack(anchor="w",pady=12)
        tk.Button(self.results,text=self.t("تغییر زبان / English","Change language / فارسی"),command=self.toggle_language,padx=12,pady=7).pack(anchor="w",pady=4)
        tk.Button(self.results,text=self.t("تغییر تم روشن/تاریک","Toggle light/dark theme"),command=self.toggle_theme,padx=12,pady=7).pack(anchor="w",pady=4)
        v=tk.BooleanVar(value=self.prefs.get("reduce_motion",False))
        def motion(): self.prefs["reduce_motion"]=v.get(); self.save()
        tk.Checkbutton(self.results,text=self.t("کاهش حرکت","Reduce motion"),variable=v,command=motion,bg=self.colors["bg"],fg=self.colors["fg"],selectcolor=self.colors["field"],activebackground=self.colors["bg"]).pack(anchor="w",pady=9)
    def open_local_tools(self):
        win=tk.Toplevel(self.root); win.title(self.t("ابزارهای دفاعی محلی","Local defensive tools")); win.geometry("600x660"); win.minsize(500,540); win.configure(bg=self.colors["bg"])
        try: win.iconbitmap(str(ICON))
        except (tk.TclError,OSError): pass
        host=tk.Frame(win,bg=self.colors["panel"]); host.pack(fill="both",expand=True,padx=12,pady=12)
        keys=("panel","local_title","hash_desc","hash_btn","log_desc","open_btn","log_filter","log_count","export_btn","tree","about_title","about")
        previous={k:getattr(self,k,None) for k in keys}; self.panel=host; self._local_tools(); self._translate()
        def close_dialog():
            win.destroy()
            for key,value in previous.items(): setattr(self,key,value)
        win.protocol("WM_DELETE_WINDOW",close_dialog)
    def check_hash(self):
        path=filedialog.askopenfilename(title=self.t("انتخاب فایل","Choose file"))
        if not path:return
        try:
            h=hashlib.sha256()
            with open(path,"rb") as f:
                for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
            digest=h.hexdigest()
            expected=simpledialog.askstring(self.t("هش مرجع","Reference hash"),self.t("SHA-256 مرجع (اختیاری):","Reference SHA-256 (optional):"))
            result=self.t("هش محاسبه شد.","Hash calculated.") if not expected else self.t("هش‌ها برابرند.","Hashes match.") if expected.strip().lower()==digest else self.t("هش‌ها متفاوت‌اند.","Hashes differ.")
            messagebox.showinfo(self.t("نتیجه","Result"),f"{result}\nSHA-256: {digest}")
        except OSError as e: messagebox.showerror(self.t("خطا","Error"),str(e))
    def open_log(self):
        path=filedialog.askopenfilename(filetypes=[("CSV and JSON","*.csv *.json"),("CSV","*.csv"),("JSON","*.json")])
        if not path:return
        try:
            if Path(path).suffix.lower()==".csv":
                with open(path,"r",encoding="utf-8-sig",newline="") as f:
                    reader=csv.DictReader(f); self.log_headers=reader.fieldnames or []; self.log_rows=list(reader)
            else:
                obj=json.loads(Path(path).read_text(encoding="utf-8-sig")); self.log_rows=obj if isinstance(obj,list) else [obj]
                keys=[]
                for row in self.log_rows:
                    if isinstance(row,dict):
                        for k in row:
                            if k not in keys: keys.append(k)
                self.log_headers=keys
                self.log_rows=[r if isinstance(r,dict) else {"value":r} for r in self.log_rows]
                if not self.log_headers: self.log_headers=["value"]
            self.filter_log()
        except (OSError,ValueError,csv.Error) as e: messagebox.showerror(self.t("خطای خواندن لاگ","Log read error"),str(e))
    def filter_log(self):
        if not self.log_headers:return
        q=norm(self.log_filter.get()); self.log_filtered=[r for r in self.log_rows if not q or q in norm(" ".join(str(r.get(h,"")) for h in self.log_headers))]
        self.tree.delete(*self.tree.get_children()); self.tree["columns"]=self.log_headers
        for col in self.log_headers: self.tree.heading(col,text=col); self.tree.column(col,width=120,minwidth=60,stretch=True)
        for row in self.log_filtered: self.tree.insert("","end",values=[str(row.get(h,"")) for h in self.log_headers])
        self.log_count.configure(text=f"{len(self.log_filtered)} / {len(self.log_rows)}")
    def export_log(self):
        if not self.log_headers: messagebox.showinfo(self.t("گزارش","Report"),self.t("ابتدا لاگ را باز کنید.","Open a log file first.")); return
        path=filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[("CSV","*.csv"),("JSON","*.json")],initialfile="voidsec-filtered-log.csv")
        if not path:return
        try:
            if Path(path).suffix.lower()==".json": Path(path).write_text(json.dumps(self.log_filtered,ensure_ascii=False,indent=2),encoding="utf-8")
            else:
                with open(path,"w",encoding="utf-8-sig",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=self.log_headers);w.writeheader();w.writerows(self.log_filtered)
            messagebox.showinfo(self.t("گزارش","Report"),self.t("ذخیره شد.","Saved."))
        except OSError as e: messagebox.showerror(self.t("خطا","Error"),str(e))

def main():
    root=tk.Tk(); VoidSecApp(root); root.mainloop()
if __name__=="__main__": main()
