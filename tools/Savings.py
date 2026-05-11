import ast

class Savings:

    def __init__(self):
        self.reset()
    
    def init(self,chat_id,db,sit):
        path = db.getUser_byChatId("stage", chat_id)
        if path!=None:
            name=sit.searchWord(path,"_st_")
            if name!=None:
                self.stage=name[1]
            
            name=sit.searchWord(path,"_g_")
            if name!=None:
                self.name_group=name[1]
                
            name=sit.searchWord(path,"_p_")
            if name!=None:
                self.name_pupil=name[1]
            
            name=sit.searchWord(path,"_pid_")
            if name!=None:
                self.id_pupil=name[1]
                
            name=sit.searchWord(path,"_gid_")
            if name!=None:
                self.id_group=name[1]
            
            name=sit.searchWord(path,"_cd_")
            if name!=None:
                self.callback_data=name[1]
            
            name=sit.searchWord(path,"_d_")
            if name!=None:
                self.data=name[1]
                if self.data.find('[')!=-1 and self.data.find('*')!=-1:
                    self.data=self.data.replace("*","'")
                    self.data=ast.literal_eval(self.data)
                    
            name=sit.searchWord(path,"_id_")
            if name!=None:
                self.id=name[1]
            
            name=sit.searchWord(path,"_md_")
            if name!=None:
                self.my_date=name[1]
                
            name=sit.searchWord(path,"_kb_")
            if name!=None:
                self.keep_back=name[1]
            
            name=sit.searchWord(path,"_ki_")
            if name!=None:
                self.keyb_in=name[1]
                self.keyb_in=self.keyb_in.replace("*","'")
                self.keyb_in=ast.literal_eval(self.keyb_in)
        
    
    def update(self,chat_id,db,sit):
        if self.stage!="":
            self.stage="_st_"+self.stage+"_st_"
        if self.name_group!="":
            self.stage+="_g_"+self.name_group+"_g_"
        if self.name_pupil!="":
            self.stage+="_p_"+self.name_pupil+"_p_"
        if self.id_pupil!="":
            if type(self.id_pupil) is int:
                self.id_pupil=str(self.id_pupil)
            self.stage+="_pid_"+self.id_pupil+"_pid_"
       
        if self.id_group!="":
            if type(self.id_group) is int:
                self.id_group=str(self.id_group)
            self.stage+="_gid_"+self.id_group+"_gid_"
       
        if self.callback_data!="":
            self.stage+="_cd_"+self.callback_data+"_cd_"
        if self.data!="":
            if type(self.data) is list:
                self.data=str(self.data)
                self.data=self.data.replace("'","*")
            else:
                self.data=str(self.data)
            self.stage+="_d_"+self.data+"_d_"
        if self.my_date!="":
            self.stage+="_md_"+self.my_date+"_md_"
        if self.id!="":
            self.id=str(self.id)
            self.stage+="_id_"+self.id+"_id_"
        if self.keep_back!="":
            self.stage+="_kb_"+self.keep_back+"_kb_"
        if self.keyb_in!="":
            self.keyb_in=str(self.keyb_in)
            self.keyb_in=self.keyb_in.replace("'","*")
            self.stage+="_ki_"+self.keyb_in+"_ki_"
        # print(self.stage)
        db.updateUser_byChatId("stage", self.stage, chat_id)
    
    def reset(self):
        self.data=""
        self.my_date=""
        self.name_pupil=""
        self.id_pupil=""
        self.name_group=""
        self.id_group=""
        self.callback_data=""
        
        self.message_id=""
        self.keyb_in=""
        self.stage=""
        self.id="-1"
        self.keep_back=""