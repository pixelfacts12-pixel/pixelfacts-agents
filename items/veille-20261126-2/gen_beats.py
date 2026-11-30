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
(0,'counter',Y,0,'ARC RAIDERS','',0,'surpris',{'to':17,'suffix':' M','prefix':'+'}),
(S[0]+1.9,'words',B,0,'DÉPASSÉ !','','🎉','',{}),
(S[1],'words',P,1,'JANVIER 2026','','📅','',{}),
(S[1]+2.0,'counter',Y,1,'10 SEMAINES APRÈS','',0,'',{'to':124,'dec':1,'suffix':' M'}),
(S[1]+4.0,'words',G,1,'LA SORTIE','','🚀','reflechit',{'corner':1}),
(S[2],'counter',P,2,'À L\'ÉTÉ','',0,'',{'v0':124,'to':163,'dec':1,'suffix':' M'}),
(S[2]+1.8,'chart',B,2,'LA HAUSSE','','','',{'r0':0,'r1':2}),
(S[3],'counter',G,3,'NOVEMBRE 2026','',0,'',{'to':17,'suffix':' M','prefix':'+'}),
(S[3]+2.0,'words',Y,3,'RAPPORT NEXON','','📊','',{}),
(S[3]+3.8,'words',B,3,'10 NOVEMBRE','','🗓️','',{}),
(S[4],'words',B,4,'MISE À JOUR','','❄️','',{}),
(S[4]+1.8,'chart',Y,4,'FROZEN TRAIL','','','montre',{'corner':1,'r0':0,'r1':3}),
(S[5],'words',P,0,'PLUS D\'UN AN','','⏳','',{}),
(S[5]+1.8,'words',Y,0,'OCTOBRE 2025','','🍂','',{}),
(S[6],'words',G,2,'CHIFFRES OFFICIELS','','✅','',{}),
(S[6]+1.5,'words',P,2,'PAS D\'ESTIMATION','','🔎','surpris',{'corner':1}),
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
