def searchIndex(data,mysymbol,s=None,f=None):
    mas_index=[]
    if s==None:
        s=0
    data=data[s:f] 
    lms=len(mysymbol)
    if lms==1:
        for symbol in data:
            if symbol==mysymbol:
                mas_index.append(s)
            s+=1
            
            
    elif lms>1:
        ld=len(data)
        ls=0
        s=0
        t=2
        
        for i in range(ld):
            ms=mysymbol[lms-1]
            md=data[i]
            if ms==md:
                ls+=1
                s=i
                j=i-1
                while data[j]==mysymbol[lms-t] and j>=0 and t<=lms: 
                    j-=1
                    t+=1
                    ls+=1
                    if ls==lms:
                        mas_index.append(s+1)
                    elif ls>lms:
                        ls=0
                        s=0
                        t=2
                else:
                    ls=0
                    t=2
    if len(mas_index)==0:
        return None
    else:
        return mas_index
def searchWord(data,mysymbol,s=None,f=None):
    if s==None:
        s=0
    data=data[s:f]
    lms=len(mysymbol)
    ld=len(data)
    ls=0
    s=0
    t=2
    mas_index=[]
    new_data=""
    if lms>1:
        for i in range(ld):
            ms=mysymbol[lms-1]
            md=data[i]
            if ms==md:
                ls+=1
                s=i
                j=i-1
                while data[j]==mysymbol[lms-t] and j>=0 and t<=lms: 
                    j-=1
                    t+=1
                    ls+=1
                    if ls==lms:
                        mas_index.append(s+1)
                    elif ls>lms:
                        ls=0
                        s=0
                        t=2
                else:
                    ls=0
                    t=2
    elif lms==1:
        for i in range(ld):
            ms=mysymbol[lms-1]
            md=data[i]
            if ms==md:
                mas_index.append(i+1)
    if len(mas_index)==2:
        new_data=[]
        new_data.append(data[:mas_index[0]-lms])
        new_data.append(data[mas_index[0]:mas_index[1]-lms])
        new_data.append(data[mas_index[1]:])
        return new_data
    elif len(mas_index)==1:
        new_data=[]
        new_data.append(data[:mas_index[0]-1])
        new_data.append(data[mas_index[0]:])
        return new_data
    else:
        return None