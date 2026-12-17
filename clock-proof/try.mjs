// Offline test runner for Deadline Clock. Run from a bolt-apps checkout.
// Uses the toolkit parser and the app's actual replace steps with Node RegExp.
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
import assert from 'node:assert/strict';
const {parseYaml,get,str}=await import(pathToFileURL(resolve('toolkit/lib/yamlsubset.mjs')));
const dir='apps/deadline-clock/';
const source=readFileSync(dir+'utilities/deadline-clock.yaml','utf8');
const listing=JSON.parse(readFileSync(dir+'bolt-app.json','utf8'));
const steps=get(get(parseYaml(source),'transform').value,'pipe').value.items;
const rules=steps.map(step=>{
  const row=get(step,'replace').value;
  const field=k=>str(get(row,k).value);
  return [new RegExp(field('from'),field('flags')),field('to')];
});
function apply(text){return rules.reduce((s,[rx,sub])=>s.replace(rx,sub),text)}
if(process.argv.length>2){
  console.log(apply(process.argv.slice(2).join(' ')));
}else{
  for (const t of listing.tests) assert.equal(apply(t.input),t.expect,t.name);
  console.log(listing.tests.length+' manifest examples passed');
  for(let m=0;m<1440;m++){
    const utc=new Date(Date.UTC(2026,11,31,0,m));
    const stamp=utc.toISOString().slice(0,16)+'Z';
    const ict=new Date(utc.getTime()+7*3600000);
    const day=ict.getUTCDate()===31?'same':'next';
    const wanted=ict.toISOString().slice(11,16)+' UTC+7 ('+day+' day) | '+stamp;
    assert.equal(apply(stamp),wanted);
    assert.equal(apply(stamp.slice(-6).replace('Z',' UTC')),wanted.replace(stamp,stamp.slice(-6).replace('Z',' UTC')));
  }
  console.log('1,440 UTC minutes passed in both forms');
  console.log('Year boundary and midnight passed');
  for(const bad of ['23:70Z','00:00 UTC+2','7:03 UTC','09:45 KST','12:01Zx','17:00Z+00:00','09:00 EST']){
    assert.equal(apply(bad),'CHECK | '+bad);
  }
  console.log('7 ambiguous or invalid examples flagged');
}
