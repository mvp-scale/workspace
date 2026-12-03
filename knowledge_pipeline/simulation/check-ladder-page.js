// check-ladder-page.js: drives the Knowledge page (Developments view) on one source, measures visible words per state, scroll and page errors, screenshots at 1440 and 390 px. Usage: node check-ladder-page.js <url> <out-prefix>
const path=require("path"),NP="/root/.npm/_npx/7d92d9a2d2ccc630/node_modules",CH="/root/.cache/puppeteer/chrome/linux-153.0.8010.36/chrome-linux64/chrome",pp=require(path.join(NP,"puppeteer"));
const sl=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const [url,prefix]=process.argv.slice(2);const br=await pp.launch({executablePath:CH,headless:true,args:["--no-sandbox","--disable-gpu"]});const out=[];
 for(const [w,h] of [[1440,900],[390,844]]){const pg=await br.newPage();const errs=[];pg.on("pageerror",e=>errs.push(String(e.message||e)));pg.on("console",m=>{if(m.type()==="error")errs.push(m.text())});
  await pg.setViewport({width:w,height:h});await pg.goto(url,{waitUntil:"networkidle0"});
  await pg.click("#b_next");await pg.waitForFunction(()=>document.querySelectorAll("#steps li.go").length===7,{timeout:600000});await sl(600);
  await pg.evaluate(()=>document.querySelectorAll("#steps li")[4].click());
  await pg.waitForFunction(()=>{const c=document.getElementById("kn_developments");return c&&c.dataset.developments&&c.dataset.developments!=="loading"},{timeout:300000});await sl(500);
  const M=async n=>{const m=await pg.evaluate(()=>{const c=document.getElementById("kn_developments");const vis=n=>{if(!n)return 0;const k=n.cloneNode(true);k.querySelectorAll("select").forEach(x=>x.remove());k.querySelectorAll("details:not([open])").forEach(d=>{[...d.children].forEach(x=>{if(x.tagName!=="SUMMARY")x.remove()})});const doc=document.createElement("div");doc.style.cssText="position:absolute;left:-9999px;width:"+n.getBoundingClientRect().width+"px";doc.append(k);document.body.append(doc);const t=k.innerText||"";doc.remove();return t.split(/\s+/).filter(Boolean).length};const t=c?c.innerText:"";return{words:vis(c),strip:vis(c&&c.querySelector(".dvs")),list:vis(c&&c.querySelector("[data-dv-list]")),detail:vis(c&&c.querySelector("[data-dv-detail-panel]")),raw:t.split(/\s+/).filter(Boolean).length,state:c&&c.dataset.developments,rows:c?c.querySelectorAll(".ldr").length:0,devrows:c?c.querySelectorAll(".dvr").length:0,ladder:!!(c&&c.querySelector("[data-ladder]")),sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,sh:document.documentElement.scrollHeight}});m.name=n;m.w=w;out.push(m);await pg.screenshot({path:`${prefix}-${n}-${w}.png`,fullPage:true})};
  await M("1-closed");
  await pg.evaluate(()=>{const b=document.querySelector("#kn_developments .ldr");if(b)b.click()});await sl(600);await M("2-domain-open");
  await pg.evaluate(()=>{const b=document.querySelector("#kn_developments .ldw .dvr");if(b)b.click()});await sl(600);await M("3-development-open");
  if(errs.length)out.push({w,errors:errs.slice(0,4)});await pg.close()}
 await br.close();for(const o of out)console.log(JSON.stringify(o))})();
