const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync('public-audit/dist/index.html','utf8');
const example=fs.readFileSync('example.csv','utf8');
assert.equal(html.match(/<textarea id="csvData"[^>]*>([^<]*)<\/textarea>/)[1],example);
const script=html.match(/<script id="csvScript">([\s\S]*?)<\/script>/)[1];
const elements=new Map();
function element(){
  return {value:'',children:[],previousElementSibling:{},append(c){this.children.push(c)},
    replaceChildren(){this.children=[]},click(){this.clicked=true}};
}
function get(id){
  if(!elements.has(id))elements.set(id,element());
  return elements.get(id);
}
get('csvData').value=example;
get('csvK').value='2';
let blob;
const context={TextEncoder,TextDecoder,Blob,URL:{createObjectURL(b){blob=b;return 'blob:test'}},
  setTimeout(){},document:{getElementById:get,createElement:element}};
vm.runInNewContext(script.replace('const el=id=>','globalThis.audit=audit; const el=id=>'),context);
const {audit}=context;
const ids=(...params)=>Array.from(audit(...params).review_ids);
assert.deepEqual(ids(example,'2',''),['C','D','E']);
assert.deepEqual(ids(example,'2','C'),['D','E']);
assert.deepEqual(ids(example.replace('C,0','C,1'),'2','C'),['D','E','A','B']);
assert.deepEqual(ids(example,'1',''),[]);
assert.deepEqual(ids(example,'0',''),[]);
assert.deepEqual(ids('\uFEFF'+example.replaceAll('\n','\r\n').replace('C,','"a,""b\nc",'),'2','"a,""b\nc"'),['D','E']);
for(const bad of ['','id,label,A,B\n1,a,a,a',example.replace('E,','A,'),example.replace('Atlas','Birch'),
  example.replace('C,',' C,'),example.replace('C,','"C"x,'),example.replace('C,','"C,'),
  example.replace('C,',','),example+'F,0,1',example+'\n','x'.repeat(1048577)])assert.throws(()=>audit(bad,'2',''));
for(const k of ['','6','-1','1.5','1e2'])assert.throws(()=>audit(example,k,''));
assert.throws(()=>audit(example,'2','Z'));
const cases=JSON.parse(fs.readFileSync(0,'utf8')||'[]');
for(const c of cases){
  const a=audit(...c.args);
  assert.equal(a.leader,c.leader);
  assert.deepEqual(Array.from(a.review_ids),c.ids);
  assert.deepEqual(Array.from(a.rivals,r=>Object.values(r)),c.rivals);
}
async function ui(){
  const attack='<img src=x onerror=alert(1)>';
  get('csvData').value=example.replace('C,',attack+',').replace('Birch',attack);
  get('csvData').oninput();
  assert.equal(get('csvResult').hidden,true);
  get('csvRun').onclick();
  assert.equal(get('csvIds').children[0].textContent,attack);
  assert.equal(get('csvRivals').children[0].children[0].textContent,attack);
  get('csvSave').onclick();
  assert.equal(JSON.parse(await blob.text()).review_ids[0],attack);
  get('csvDownload').onclick();
  assert.equal(await blob.text(),example);
  get('csvFile').files=[new Blob([example])];
  await get('csvFile').onchange();
  assert.equal(get('csvSummary').textContent,'3 more checks');
  get('csvFile').files=[new Blob([new Uint8Array([255])])];
  await get('csvFile').onchange();
  assert.match(get('csvError').textContent,/UTF-8/);
  get('csvExample').onclick();
  assert.equal(get('csvResult').hidden,false);
  console.log('CSV, UI stubs, JSON export passed. Python comparisons:',cases.length);
}
ui().catch(e=>{console.error(e);process.exitCode=1});
