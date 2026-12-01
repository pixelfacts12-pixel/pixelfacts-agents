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
(0,'counter',Y,0,'CONSOLES AU ROYAUME-UNI','',0,'surpris',{'to':1000000,'v0':0}),
(S[0]+2.6,'counter',P,2,'SEMAINES','',0,'',{'to':52}),
(S[1],'race',Y,0,'52 CONTRE 82','','','',{'r0':0,'r1':0.64,'rows':[['SWITCH 2',52,'#FF5FA2'],['SWITCH',82,'#5ECBFF']]}),
(S[1]+1.9,'race',G,0,'LA SWITCH SUIT','','','',{'r0':0.64,'r1':1,'rows':[['SWITCH 2',52,'#FF5FA2'],['SWITCH',82,'#5ECBFF']]}),
(S[2],'counter',G,3,'SEMAINES DE PLUS','',0,'',{'to':30,'prefix':'+'}),
(S[2]+1.6,'words',P,3,'UNE VRAIE COURSE','','🏁','',{}),
(S[3],'words',Y,3,'LES PLUS RAPIDES','','🏆','',{}),
(S[3]+1.7,'race',B,0,'WII ET PS5','','','',{'r0':0,'r1':0.48,'rows':[['WII / PS5',39,'#FFD628'],['SWITCH 2',52,'#FF5FA2'],['SWITCH',82,'#5ECBFF']]}),
(S[3]+3.7,'counter',Y,4,'SEMAINES','',0,'',{'to':39}),
(S[4],'words',P,4,'6e PLACE','','🏅','',{}),
(S[4]+1.9,'words',B,4,'EX ÆQUO','XBOX ONE','🤝','surpris',{'corner':1}),
(S[5],'words',G,3,'DEUXIÈME','DE NINTENDO','🥈','',{}),
(S[5]+2.2,'words',Y,3,'DERRIÈRE LA WII','','👑','',{}),
(S[6],'words',B,2,'THE GAME BUSINESS','','📊','',{}),
(S[6]+2.0,'words',P,2,'JUIN 2026','','🗓️','',{}),
(S[7],'cta',Y,0,'','','','coucou',{}),
]
total=round(t-0.12+0.3,2)
out=['export type Beat = {start:number;end:number;kind:"words"|"counter"|"chart"|"cta"|"remote"|"compass"|"frise"|"race";accent:string;bg:number;label:string;sub:string;icon:string;mascot:string;to?:number;v0?:number;dec?:number;suffix?:string;prefix?:string;corner?:number;nofmt?:number;r0?:number;r1?:number;v1?:number;rows?:[string,number,string][];};','export const TOTAL = %s;'%total,'export const BEATS: Beat[] = [']
for i,b in enumerate(B_):
    end=B_[i+1][0] if i+1<len(B_) else total
    d={'start':round(b[0],2),'end':round(end,2),'kind':b[1],'accent':b[2],'bg':b[3],'label':b[4],'sub':b[5],'icon':b[6] if isinstance(b[6],str) else '','mascot':b[7]}
    d.update(b[8]); out.append(json.dumps(d,ensure_ascii=False)+',')
out.append('];'); out.append('export const WORDS = '+json.dumps(words,ensure_ascii=False)+';')
open('remotion/src/beats.ts','w').write('\n'.join(out)); print(total, [round(B_[i+1][0]-B_[i][0],1) for i in range(len(B_)-1)])
