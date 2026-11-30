import json,re,subprocess
lines=[l.split('|',2)[2].strip() for l in open('lignes.txt',encoding='utf-8') if l.strip()]
durs=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voix_l/l{i+1}.wav']))for i in range(len(lines))]
starts=[];t=0
for d in durs: starts.append(t); t+=d+0.12
words=[]
for s,d,l in zip(starts,durs,lines):
    toks=re.findall(r"[^\s]+",l); w=[len(x)+2 for x in toks]; tot=sum(w); sp=d-0.1; c=s
    for x,ww in zip(toks,w):
        e=c+sp*ww/tot; words.append({'start':round(c,2),'end':round(e,2),'text':x}); c=e
S=starts
Y,B,P,G='#FFD628','#5ECBFF','#FF5FA2','#7CFF8A'

B_=[
(0,'counter',Y,0,'DRAGON QUEST','',0,'surpris',{'to':100,'suffix':' M'}),
(S[0]+1.9,'words',B,0,'LA SÉRIE CULTE','','🏰','',{}),
(S[1],'frise',Y,1,'27 MAI 1986','',0,'',{'r0':0,'r1':0}),
(S[1]+2.0,'words',P,1,'AU JAPON','','🗾','',{}),
(S[2],'words',G,1,'SUR NES','','🕹️','',{}),
(S[2]+1.7,'words',Y,2,'IL Y A 40 ANS','','⏳','reflechit',{'corner':1}),
(S[3],'words',B,2,'DES HÉROS','','⚔️','',{}),
(S[3]+1.7,'words',P,2,'DES MONSTRES','','👾','',{}),
(S[3]+3.4,'compass',G,2,'EN ROUTE !','','','montre',{'corner':1}),
(S[4],'words',Y,3,'16 SEPT. 2026','','📣','',{}),
(S[4]+1.9,'counter',G,3,'EXEMPLAIRES','',0,'',{'to':100,'suffix':' M'}),
(S[4]+4.0,'words',B,3,'VENTES NUMÉRIQUES','','💾','',{'corner':1}),
(S[5],'frise',P,4,'40 ANS','',0,'',{'r0':0,'r1':1}),
(S[5]+1.6,'words',Y,4,'JOYEUX ANNIV. !','','🎂','surpris',{'corner':1}),
(S[6],'words',B,0,'UN 12e ÉPISODE','','📜','',{}),
(S[6]+1.8,'words',P,0,'SANS DATE','','❓','',{}),
(S[7],'words',Y,4,'40 ANS DE NOSTALGIE','','💛','',{}),
(S[7]+1.6,'compass',G,1,"L'AVENTURE CONTINUE",'','','montre',{'corner':1}),
(S[8],'cta',Y,0,'','','','coucou',{}),
]
total=round(t-0.12+0.3,2)
out=['export type Beat = {start:number;end:number;kind:"words"|"counter"|"chart"|"cta"|"remote"|"compass"|"frise";accent:string;bg:number;label:string;sub:string;icon:string;mascot:string;to?:number;v0?:number;dec?:number;suffix?:string;prefix?:string;corner?:number;nofmt?:number;r0?:number;r1?:number;v1?:number;};','export const TOTAL = %s;'%total,'export const BEATS: Beat[] = [']
for i,b in enumerate(B_):
    end=B_[i+1][0] if i+1<len(B_) else total
    d={'start':round(b[0],2),'end':round(end,2),'kind':b[1],'accent':b[2],'bg':b[3],'label':b[4],'sub':b[5],'icon':b[6] if isinstance(b[6],str) else '','mascot':b[7]}
    d.update(b[8]); out.append(json.dumps(d,ensure_ascii=False)+',')
out.append('];'); out.append('export const WORDS = '+json.dumps(words,ensure_ascii=False)+';')
open('remotion/src/beats.ts','w').write('\n'.join(out)); print(total, [round(B_[i+1][0]-B_[i][0],1) for i in range(len(B_)-1)])
