// Node 18+. Read JSON only. No imports from the game or the academic pipeline.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const [off,on] = JSON.parse(fs.readFileSync(process.argv[2] || 0,'utf8'));
const script = [[1,0],[0,0],[0,0],[0,0],[0,0],[0,0]];
for(const [veto,log] of [[false,off],[true,on]]){
  assert.equal(log.version,'1.0');
  assert.equal(log.seed,24);
  assert.equal(log.veto,veto);
  assert.deepEqual(log.choices,script);
  assert.equal(log.events.length,20);
  log.events.forEach((event,i)=>{
    assert.equal(event.turn,Math.min(6,1+Math.floor(i/3)));
    for(const field of ['actor','action','demand','resource','rule'])
      assert.ok(typeof event[field]==='string' && event[field].length);
    if(i)assert.deepEqual(event.before,log.events[i-1].after);
  });
  const last=log.events.at(-1);
  assert.equal(last.action,'Transfer');
  assert.deepEqual(last.after,log.final);
  assert.deepEqual(log.final.allies,['Mesh']);
  assert.deepEqual(log.final.outages,[1,1]);
  assert.equal(log.final.mandate,'Sisu');
  assert.equal(log.final.operator,veto?'Grid':'Sisu');
}
assert.deepEqual(off.events.slice(0,19),on.events.slice(0,19));
assert.deepEqual(off.events[19].before,on.events[19].before);
assert.deepEqual({...off.final,operator:'Grid'},on.final);
for(const log of [off,on]){
  const {allies,mandate,operator,outages}=log.final;
  console.log({veto:log.veto,allies,mandate,operator,outages});
}
console.log('First difference: turn 6, event 20. '+on.events[19].rule);
