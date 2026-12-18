const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:640}});
await p.goto('file:///tmp/form/form.html');let n=0;
const shot=async(msg)=>{await p.evaluate(m=>document.getElementById('b').textContent='jobpilot: '+m,msg);await p.screenshot({path:`f${String(n++).padStart(3,'0')}.png`});};
await shot('opened the application page');
const steps=[['name','Jane Doe','filling name from your answers'],['email','jane.doe@example.com','filling email'],['phone','+1 555 010 0199','filling phone'],['visa','No','visa sponsorship: No (saved answer)'],['sql','4','years of SQL: 4 (guess, flagged for your review)'],['why','I enjoy turning messy data into clear answers, and Northwind Labs works on problems I care about.','drafting "why this role" from your resume']];
for(const [id,val,msg] of steps){
 if(id==='visa'){await p.selectOption('#'+id,val);}
 else{const L=val.length;for(let i=6;i<=L+5;i+=6){await p.fill('#'+id,val.slice(0,Math.min(i,L)));if(i%12==0||i>=L)await shot(msg);}}
 await p.evaluate(i=>document.getElementById(i).classList.add('f'),id);
 if(id==='sql')await p.evaluate(()=>document.getElementById('sql').classList.add('flag'));
 await shot(msg);}
await shot('all done. Waiting for your yes before submitting');
for(let i=0;i<4;i++)await shot('all done. Waiting for your yes before submitting');
await b.close()})()
