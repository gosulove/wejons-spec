// Rebuild all stable mockups:  npm i && node render.js   (needs python3 and Google Chrome)
const {execSync}=require('child_process'),fs=require('fs');
for (const g of ['g13.py','g14.py','g20.py','g21.py']) execSync('python3 '+g,{stdio:'inherit'});
const out=[['W11','v1.0/01-welcome'],['N3','v1.0/02-name'],['W11b','v1.1/01-welcome'],['W20','v2.0/01-welcome'],['N20','v2.0/02-name'],['W21','v2.1/01-welcome']];
const {chromium}=require('playwright-core');(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:2650,height:1370}});
 for(const [k,n] of out){await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(900);await p.screenshot({path:'../'+n+'.png'});console.log(n)}
 await b.close()})();
