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
(0,'counter',Y,0,'VISITES','',0,'surpris',{'to':118,'suffix':' M','prefix':'+'}),
(S[0]+2.0,'words',B,0,'À PEINE 1 MOIS','','📅','',{}),
(S[1],'words',P,1,'HYPER REALISTIC RAGDOLL','','🧸','',{}),
(S[1]+2.1,'words',G,1,'BAC À SABLE DE PHYSIQUE','','⚙️','reflechit',{'corner':1}),
(S[2],'words',Y,2,'CRÉÉ LE 29 OCTOBRE','','🗓️','',{}),
(S[2]+2.0,'counter',B,2,'2026','',0,'',{'to':2026,'v0':2000,'nofmt':1}),
(S[3],'counter',P,3,'JOUEURS EN MÊME TEMPS','',0,'',{'to':90194}),
(S[3]+2.0,'words',G,3,'LE 30 NOVEMBRE','','👥','',{}),
(S[4],'counter',Y,4,'MIS EN FAVORI','',0,'',{'to':363159}),
(S[4]+1.7,'words',P,4,'DES FAVORIS !','','⭐','',{}),
(S[5],'counter',G,0,'AVIS POSITIFS','',0,'',{'to':92,'suffix':' %'}),
(S[5]+1.6,'words',B,0,'BIEN NOTÉ','','👍','',{}),
(S[6],'curve',B,1,'118 M DE VISITES','','','',{}),
(S[6]+1.6,'words',Y,2,'CHIFFRES ROBLOX','','🔎','montre',{'corner':1}),
(S[7],'cta',Y,0,'','','','coucou',{}),
]
total=round(t-0.12+0.3,2)
out=['export type Beat = {start:number;end:number;kind:"words"|"curve"|"counter"|"chart"|"cta"|"remote"|"compass"|"frise";accent:string;bg:number;label:string;sub:string;icon:string;mascot:string;to?:number;v0?:number;dec?:number;suffix?:string;prefix?:string;corner?:number;nofmt?:number;r0?:number;r1?:number;v1?:number;};','export const TOTAL = %s;'%total,'export const BEATS: Beat[] = [']
for i,b in enumerate(B_):
    end=B_[i+1][0] if i+1<len(B_) else total
    d={'start':round(b[0],2),'end':round(end,2),'kind':b[1],'accent':b[2],'bg':b[3],'label':b[4],'sub':b[5],'icon':b[6] if isinstance(b[6],str) else '','mascot':b[7]}
    d.update(b[8]); out.append(json.dumps(d,ensure_ascii=False)+',')
out.append('];'); out.append('export const WORDS = '+json.dumps(words,ensure_ascii=False)+';')
open('remotion/src/beats.ts','w').write('\n'.join(out)); print(total, [round(B_[i+1][0]-B_[i][0],1) for i in range(len(B_)-1)])
