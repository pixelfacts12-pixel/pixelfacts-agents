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
(0,'counter',Y,0,'ARC RAIDERS','',0,'surpris',{'to':17,'suffix':' M'}),
(S[0]+1.9,'words',B,0,'PLUS DE 17 M','','🔥','',{}),
(S[1],'words',P,2,'OCTOBRE 2025','','🚀','',{}),
(S[1]+1.5,'words',G,1,'LANCÉ !','','🎮','',{'corner':1}),
(S[2],'chart',Y,3,'JANVIER 2026','',0,'',{'r0':0,'r1':0}),
(S[2]+1.9,'words',B,4,'10 SEMAINES','','⏱️','reflechit',{'corner':1}),
(S[3],'chart',P,3,'AOÛT 2026','',0,'',{'r0':0,'r1':0.5}),
(S[3]+1.9,'words',Y,0,'NEXON ANNONCE','','📣','',{}),
(S[4],'chart',G,3,'10 NOV. 2026','',0,'',{'r0':0.5,'r1':1}),
(S[4]+2.3,'counter',Y,3,'EXEMPLAIRES','',0,'',{'to':17,'suffix':' M+'}),
(S[5],'words',B,2,'FROZEN TRAIL','','❄️','',{}),
(S[5]+1.7,'words',P,2,'MISE À JOUR','','🆕','montre',{'corner':1}),
(S[6],'chart',Y,3,'12 → 16 → 17','',0,'',{'r0':1,'r1':1}),
(S[6]+2.0,'words',G,4,'ÇA CONTINUE','','📈','surpris',{'corner':1}),
(S[7],'cta',Y,0,'','','','coucou',{}),
]
total=round(t-0.12+0.3,2)
out=['export type Beat = {start:number;end:number;kind:"words"|"counter"|"chart"|"cta"|"remote"|"compass"|"frise";accent:string;bg:number;label:string;sub:string;icon:string;mascot:string;to?:number;v0?:number;dec?:number;suffix?:string;prefix?:string;corner?:number;nofmt?:number;r0?:number;r1?:number;v1?:number;};','export const TOTAL = %s;'%total,'export const BEATS: Beat[] = [']
for i,b in enumerate(B_):
    end=B_[i+1][0] if i+1<len(B_) else total
    d={'start':round(b[0],2),'end':round(end,2),'kind':b[1],'accent':b[2],'bg':b[3],'label':b[4],'sub':b[5],'icon':b[6] if isinstance(b[6],str) else '','mascot':b[7]}
    d.update(b[8]); out.append(json.dumps(d,ensure_ascii=False)+',')
out.append('];'); out.append('export const WORDS = '+json.dumps(words,ensure_ascii=False)+';')
open('remotion/src/beats.ts','w').write('\n'.join(out)); print(total, [round(B_[i+1][0]-B_[i][0],1) for i in range(len(B_)-1)])
