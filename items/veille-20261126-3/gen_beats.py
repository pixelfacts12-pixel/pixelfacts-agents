import json,re,subprocess
lines=[l.split('|',1)[1].strip() for l in open('lignes.txt',encoding='utf-8') if l.strip()]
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
(0,'words',Y,0,'UNE CONSOLE','','⚡','surpris',{}),
(1.7,'words',P,1,'BAT SON AÎNÉE','DE 30 SEMAINES','🏁','',{}),
(S[1],'words',B,3,'1 MILLION','AU ROYAUME-UNI','🏆','',{}),
(S[1]+1.7,'counter',G,2,'VENTES','',0,'',{'to':1000000}),
(S[2],'counter',Y,0,'SEMAINES','',0,'',{'to':52}),
(S[2]+1.8,'words',P,1,"MOINS D'UN AN",'','🗓️','',{}),
(S[3],'race',G,0,'LA COURSE','',"",'',{'v0':52,'v1':82,'l0':'LA NOUVELLE','l1':'LA PREMIÈRE'}),
(S[3]+2.5,'counter',P,2,'SEMAINES POUR LA 1RE','',0,'',{'to':82}),
(S[4],'words',Y,3,'30 SEMAINES','DE PLUS','⏩','',{}),
(S[4]+1.6,'counter',B,1,"D'ÉCART",'',0,'reflechit',{'to':7,'suffix':' MOIS','corner':1}),
(S[5],'words',G,0,'MÊME TEMPS','QU\'UNE AUTRE CONSOLE','🤝','',{}),
(S[5]+2.1,'counter',Y,2,'SEMAINES AUSSI','',0,'',{'to':52}),
(S[6],'words',P,3,'39 SEMAINES','POUR LES CHAMPIONNES','🥇','',{}),
(S[6]+1.9,'bars',B,1,'SEMAINES','',"",'',{'v0':52,'v1':39,'l0':'ELLE','l1':'WII, PS5','unit':'','dec':0}),
(S[7],'words',Y,0,'SIXIÈME','À ÉGALITÉ','🏅','surpris',{'corner':1}),
(S[7]+2.0,'words',B,4,'AU ROYAUME-UNI','','🌍','',{}),
(S[8],'words',G,2,'THE GAME BUSINESS','LA SOURCE','📰','',{}),
(S[8]+2.1,'words',P,1,'DÉBUT JUIN 2026','','🗓️','',{}),
(S[9],'cta',Y,0,'','','','coucou',{}),
]
total=round(t-0.12+0.3,2)
out=['export type Beat = {start:number;end:number;kind:"words"|"counter"|"chart"|"bars"|"race"|"cta";accent:string;bg:number;label:string;sub:string;icon:string;mascot:string;to?:number;dec?:number;suffix?:string;prefix?:string;corner?:number;r0?:number;r1?:number;v0?:number;v1?:number;l0?:string;l1?:string;unit?:string;};','export const TOTAL = %s;'%total,'export const BEATS: Beat[] = [']
for i,b in enumerate(B_):
    end=B_[i+1][0] if i+1<len(B_) else total
    d={'start':round(b[0],2),'end':round(end,2),'kind':b[1],'accent':b[2],'bg':b[3],'label':b[4],'sub':b[5],'icon':b[6] if isinstance(b[6],str) else '','mascot':b[7]}
    d.update(b[8]); out.append(json.dumps(d,ensure_ascii=False)+',')
out.append('];'); out.append('export const WORDS = '+json.dumps(words,ensure_ascii=False)+';')
open('remotion/src/beats.ts','w').write('\n'.join(out)); print(total, [round(B_[i+1][0]-B_[i][0],1) for i in range(len(B_)-1)])
