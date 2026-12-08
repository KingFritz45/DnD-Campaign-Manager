"""D&D Campaign Manager — desktop interface and form validation."""
import tkinter as tk
import customtkinter as ctk

ctk.set_appearance_mode("dark")
from tkinter import ttk, messagebox
from datetime import date
from models import Campaign, Player, Character, Session
from repository import (CampaignRepository, PlayerRepository,
                        CharacterRepository, SessionRepository)

BG, PANEL, GOLD, TEXT, MUTED = '#111318', '#1C2028', '#D6B36A', '#F4E8D0', '#9CA3AF'

# Field definitions: attribute, label, input type, maximum length.
FIELDS = {
    'Campaigns': [('campaign_name','Campaign name','text',100), ('dungeon_master','Dungeon Master','text',100), ('description','Description','notes',500), ('start_date','Start date (YYYY-MM-DD)','date',0), ('status','Status','status',0)],
    'Players': [('first_name','First name','text',50), ('last_name','Last name','text',50), ('email','Email','text',100)],
    'Characters': [('player_id','Player','player',0), ('campaign_id','Campaign','campaign',0), ('character_name','Character name','text',100), ('race','Race','text',50), ('character_class','Class','text',50), ('character_level','Level','int',0), ('max_hit_points','Maximum HP','int',0), ('current_hit_points','Current HP','int',0)],
    'Sessions': [('campaign_id','Campaign','campaign',0), ('session_title','Session title','text',100), ('session_date','Session date (YYYY-MM-DD)','date',0), ('session_notes','Session notes','notes',0)]
}


class CampaignManagerApp:
    """Coordinate navigation, repository operations and desktop views."""

    def __init__(self, root):
        self.root = root
        root.title('D&D Campaign Manager')
        root.geometry('1280x780')
        root.minsize(1000, 650)
        root.configure(fg_color=BG)
        self.repositories = {'Campaigns': CampaignRepository(), 'Players': PlayerRepository(),
                             'Characters': CharacterRepository(), 'Sessions': SessionRepository()}
        self.models = {'Campaigns': Campaign, 'Players': Player, 'Characters': Character, 'Sessions': Session}
        self.singular = {'Campaigns':'campaign','Players':'player','Characters':'character','Sessions':'session'}
        self.configure_styles()
        sidebar = ctk.CTkFrame(root, fg_color=PANEL, width=230, corner_radius=0)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        ctk.CTkLabel(sidebar, text='D&D', text_color=GOLD,
                     font=('TkDefaultFont', 32, 'bold')).pack(pady=(28, 0))
        ctk.CTkLabel(sidebar, text='CAMPAIGN\nMANAGER', text_color=GOLD,
                     font=('TkDefaultFont', 15, 'bold')).pack(pady=(0, 30))
        self.nav = {}
        for page in ('Dashboard','Campaigns','Players','Characters','Sessions','Reports'):
            self.nav[page] = ctk.CTkButton(sidebar, text=page, anchor='w', height=46,
                fg_color=PANEL, hover_color='#403729', text_color=TEXT,
                font=('TkDefaultFont', 17), command=lambda p=page: self.navigate(p))
            self.nav[page].pack(fill='x', padx=12, pady=4)
        ctk.CTkLabel(sidebar, text='SQLITE  •  LOCAL', text_color=MUTED).pack(side='bottom', pady=20)
        self.content = ctk.CTkFrame(root, fg_color=BG, corner_radius=0)
        self.content.pack(fill='both', expand=True, padx=26, pady=22)
        self.navigate('Dashboard')

    def button(self, parent, text, command):
        """Create a consistent action button."""
        primary = text in ('Add', 'Save')
        danger = text == 'Delete'
        return ctk.CTkButton(parent, text=text, command=command, height=42,
            width=105, corner_radius=8,
            fg_color=GOLD if primary else '#792F3E' if danger else '#30343D',
            hover_color='#B99855' if primary else '#464B56',
            text_color=BG if primary else TEXT, font=('TkDefaultFont', 16))

    def configure_styles(self):
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure('Treeview', background=PANEL, fieldbackground=PANEL, foreground=TEXT,
                        rowheight=44, borderwidth=0, relief='flat', font=('TkDefaultFont', -18))
        style.configure('Treeview.Heading', background='#363844', foreground=GOLD,
                        font=('TkDefaultFont', -18, 'bold'), relief='flat', borderwidth=0)
        style.map('Treeview', background=[('selected','#66532E')], foreground=[('selected','white')])
        style.configure('Vertical.TScrollbar', background='#414550', troughcolor=PANEL, bordercolor=PANEL, arrowcolor=MUTED)
        style.configure('Horizontal.TScrollbar', background='#414550', troughcolor=PANEL, bordercolor=PANEL, arrowcolor=MUTED)
        style.configure('TButton', font=('TkDefaultFont', 10), padding=7)

    def label(self, parent, text, size=16, color=TEXT):
        return ctk.CTkLabel(parent, text=text, text_color=color, font=('TkDefaultFont',size))

    def navigate(self, page):
        self.page = page
        for widget in self.content.winfo_children():
            widget.destroy()
        for name, button in self.nav.items():
            button.configure(fg_color='#403729' if name == page else PANEL, text_color=GOLD if name == page else TEXT)
        self.label(self.content, page, 32, GOLD).pack(anchor='w')
        try:
            if page == 'Dashboard': self.show_dashboard()
            elif page == 'Reports': self.show_reports()
            else: self.show_records()
        except Exception as error:
            messagebox.showerror('Database error', str(error), parent=self.root)
            self.button(self.content, text='Retry', command=lambda: self.navigate(page)).pack(pady=15)

    def read(self, page):
        return getattr(self.repositories[page], 'get_all_' + page.lower())()

    def lookup(self):
        self.campaigns = {c.campaign_id: c.campaign_name for c in self.read('Campaigns')}
        self.players = {p.player_id: p.full_name for p in self.read('Players')}

    def table(self, columns):
        frame = ctk.CTkFrame(self.content, fg_color=PANEL, corner_radius=10)
        frame.pack(fill='both', expand=True, pady=10)
        tree = ttk.Treeview(frame, columns=columns, show='headings', selectmode='browse')
        for col in columns:
            tree.heading(col, text=col, anchor="center")
            tree.column(col, width=155, minwidth=100, anchor="center")
        y = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        x = ttk.Scrollbar(frame, orient='horizontal', command=tree.xview)
        tree.configure(yscrollcommand=y.set, xscrollcommand=x.set)
        frame.rowconfigure(0, weight=1); frame.columnconfigure(0, weight=1)
        tree.grid(row=0,column=0,sticky='nsew'); y.grid(row=0,column=1,sticky='ns'); x.grid(row=1,column=0,sticky='ew')
        tree.tag_configure('even', background='#20242D')
        tree.tag_configure('odd', background=PANEL)
        return tree

    def show_dashboard(self):
        self.label(self.content, 'Your adventure at a glance', 16, MUTED).pack(anchor='w', pady=(0,20))
        stats = self.repositories['Characters'].get_dashboard_stats()
        cards = ctk.CTkFrame(self.content,fg_color=BG); cards.pack(fill='x')
        for name, count in stats.items():
            card = ctk.CTkFrame(cards,fg_color=PANEL,corner_radius=12); card.pack(side='left',fill='x',expand=True,padx=4)
            self.label(card,name,14,MUTED).pack(pady=(18,0)); self.label(card,str(count),32,GOLD).pack(pady=(0,18))
        self.label(self.content,'Campaign overview',20,GOLD).pack(anchor='w',pady=(24,0))
        tree = self.table(('Campaign','Dungeon Master','Start date','Status'))
        for c in self.read('Campaigns'):
            tree.insert('', 'end', values=(c.campaign_name,c.dungeon_master,c.start_date,c.status))
        self.button(self.content,text='Refresh',command=lambda:self.navigate('Dashboard')).pack(anchor='e')

    def show_records(self):
        self.lookup()
        self.records = self.read(self.page)
        self.label(self.content,'Manage records, search and filter your adventure.',16,MUTED).pack(anchor='w',pady=(0,12))
        tools = ctk.CTkFrame(self.content,fg_color=BG); tools.pack(fill='x')
        for text, action in [('Add',lambda:self.edit_record()),('Edit',self.edit_selected),('Delete',self.delete_selected),('Refresh',lambda:self.navigate(self.page))]:
            self.button(tools,text=text,command=action).pack(side='left',padx=(0,6))
        filters = ctk.CTkFrame(self.content,fg_color=BG); filters.pack(fill='x',pady=12)
        self.search = tk.StringVar(); self.filter = tk.StringVar(value='All')
        self.label(filters,'Search').pack(side='left',padx=(0,6))
        ctk.CTkEntry(filters,textvariable=self.search,width=230,height=42,font=('TkDefaultFont',16),fg_color=PANEL,border_color='#414550').pack(side='left')
        choices = ['All']
        if self.page in ('Characters','Sessions'):
            choices += [f'{i}: {name}' for i,name in self.campaigns.items()]
        elif self.page == 'Campaigns': choices += ['Planned','Active','Completed']
        if len(choices)>1:
            ctk.CTkComboBox(filters,variable=self.filter,values=choices,state='readonly',width=230,height=42,font=('TkDefaultFont',16),fg_color=PANEL,border_color='#414550',button_color='#403729').pack(side='left',padx=10)
        self.button(filters,text='Clear filters',command=self.clear_filters).pack(side='left',padx=8)
        columns = ['ID'] + [f[1].split(' (')[0] for f in FIELDS[self.page] if f[2]!='notes']
        if self.page=='Characters': columns += ['Health']
        self.tree = self.table(columns)
        self.tree.column('ID',width=65,stretch=False)
        self.tree.bind('<Double-1>',lambda event:self.edit_selected())
        self.count = self.label(self.content,'',14,MUTED); self.count.pack(anchor='w')
        self.search.trace_add('write',lambda *_:self.render_records())
        self.filter.trace_add('write',lambda *_:self.render_records())
        self.render_records()

    def clear_filters(self):
        self.search.set(''); self.filter.set('All')

    def record_id(self, record):
        return getattr(record,self.singular[self.page]+'_id')

    def render_records(self):
        self.tree.delete(*self.tree.get_children())
        shown=0; query=self.search.get().strip().casefold(); selected=self.filter.get()
        for record in self.records:
            if selected!='All':
                if self.page=='Campaigns' and record.status!=selected: continue
                if self.page in ('Characters','Sessions') and str(record.campaign_id)!=selected.split(':',1)[0]: continue
            values=[self.record_id(record)]; search_values=[]
            for attr, _, kind, _ in FIELDS[self.page]:
                value=getattr(record,attr)
                if kind=='campaign': value=self.campaigns.get(value,value)
                if kind=='player': value=self.players.get(value,value)
                search_values.append(str(value or ''))
                if kind!='notes': values.append(value if value is not None else '')
            if self.page=='Characters': values.append(f'{record.health_percentage:.0f}% · {record.health_status}')
            if query and query not in ' '.join(search_values).casefold(): continue
            self.tree.insert('','end',iid=str(values[0]),values=values,tags=('even' if shown % 2 == 0 else 'odd',)); shown+=1
        self.count.configure(text=f'Showing {shown} of {len(self.records)} records')

    def selected_record(self):
        selection=self.tree.selection()
        if not selection:
            messagebox.showinfo('Select a record','Select a row first.',parent=self.root); return None
        return next((r for r in self.records if str(self.record_id(r))==selection[0]),None)

    def edit_selected(self):
        record=self.selected_record()
        if record is not None: self.edit_record(record)

    def delete_selected(self):
        record=self.selected_record()
        if record is None: return
        if not messagebox.askyesno('Confirm deletion',f'Delete {record}?',parent=self.root): return
        try:
            result=getattr(self.repositories[self.page],'delete_'+self.singular[self.page])(self.record_id(record))
            if not result: messagebox.showwarning('Not found','Record no longer exists.',parent=self.root)
            self.navigate(self.page)
        except Exception as error:
            messagebox.showerror('Cannot delete',f'The record may be referenced by other records.\n\n{error}',parent=self.root)

    def edit_record(self, record=None):
        page=self.page; singular=self.singular[page]
        dialog=ctk.CTkToplevel(self.root); dialog.title(('Edit ' if record else 'Add ')+singular)
        dialog.configure(fg_color=PANEL); dialog.transient(self.root); dialog.grab_set()
        form=ctk.CTkFrame(dialog,fg_color=PANEL); form.pack(fill='both',expand=True,padx=22,pady=16)
        widgets={}
        defaults={'character_level':1,'max_hit_points':1,'current_hit_points':1,'status':'Planned'}
        for row,(attr,label,kind,limit) in enumerate(FIELDS[page]):
            self.label(form,label).grid(row=row,column=0,sticky='nw',pady=6,padx=(0,12))
            value=getattr(record,attr) if record else defaults.get(attr,date.today() if kind=='date' else '')
            if kind=='notes':
                widget=ctk.CTkTextbox(form,width=350,height=100,font=('TkDefaultFont',16),wrap='word',fg_color=BG); widget.insert('1.0',value or '')
            elif kind in ('player','campaign','status'):
                options=['Planned','Active','Completed'] if kind=='status' else [f'{i}: {name}' for i,name in (self.players if kind=='player' else self.campaigns).items()]
                widget=ctk.CTkComboBox(form,values=options or [''],state='readonly',width=350,font=('TkDefaultFont',16),fg_color=BG)
                if kind=='status': widget.set(value)
                else: widget.set(next((o for o in options if o.split(':',1)[0]==str(value)),''))
            else:
                widget=ctk.CTkEntry(form,width=350,font=('TkDefaultFont',16),fg_color=BG); widget.insert(0,str(value or ''))
                if value==0: widget.insert(0,'0')
            widget.grid(row=row,column=1,sticky='ew',pady=6); widgets[attr]=widget
        def save():
            try:
                values=[]
                for attr,label,kind,limit in FIELDS[page]:
                    widget=widgets[attr]; raw=(widget.get('1.0','end-1c') if kind=='notes' else widget.get()).strip()
                    if limit and len(raw)>limit: raise ValueError(f'{label} must be at most {limit} characters.')
                    if kind=='notes': value=raw or None
                    elif not raw: raise ValueError(f'{label} is required.')
                    elif kind=='date': value=date.fromisoformat(raw)
                    elif kind=='int': value=int(raw)
                    elif kind in ('player','campaign'): value=int(raw.split(':',1)[0])
                    else: value=raw
                    values.append(value)
                item=self.models[page](self.record_id(record) if record else 0,*values)
                if page=='Characters' and not (1<=item.character_level<=20 and item.max_hit_points>0 and 0<=item.current_hit_points<=item.max_hit_points):
                    raise ValueError('Level must be 1–20 and HP must be between zero and maximum HP (maximum must be positive).')
                if page=='Players' and ('@' not in item.email or '.' not in item.email.split('@')[-1]): raise ValueError('Enter a valid email address.')
                result=getattr(self.repositories[page],('update_' if record else 'create_')+singular)(item)
                if not result: raise ValueError('Record could not be saved.')
            except Exception as error:
                messagebox.showerror('Unable to save',str(error),parent=dialog); return
            dialog.destroy(); self.navigate(page)
        buttons=ctk.CTkFrame(form,fg_color=PANEL); buttons.grid(row=len(widgets),column=0,columnspan=2,sticky='e',pady=12)
        self.button(buttons,text='Cancel',command=dialog.destroy).pack(side='left',padx=6)
        self.button(buttons,text='Save',command=save).pack(side='left')

    def show_reports(self):
        self.label(self.content,'Campaign statistics calculated from current database records.',16,MUTED).pack(anchor='w',pady=12)
        campaigns=self.read('Campaigns'); characters=self.read('Characters'); sessions=self.read('Sessions')
        tree=self.table(('Campaign','Characters','Players','Sessions','Average level','Total HP'))
        for campaign in campaigns:
            group=[c for c in characters if c.campaign_id==campaign.campaign_id]
            count=sum(s.campaign_id==campaign.campaign_id for s in sessions)
            average=f'{sum(c.character_level for c in group)/len(group):.1f}' if group else '—'
            hp=f'{sum(c.current_hit_points for c in group)} / {sum(c.max_hit_points for c in group)}'
            tree.insert('','end',values=(campaign.campaign_name,len(group),len({c.player_id for c in group}),count,average,hp))
        self.button(self.content,text='Refresh reports',command=lambda:self.navigate('Reports')).pack(anchor='e')


def launch():
    """Start the desktop application."""
    root = ctk.CTk()
    app = CampaignManagerApp(root)
    root.mainloop()


if __name__ == '__main__':
    launch()
