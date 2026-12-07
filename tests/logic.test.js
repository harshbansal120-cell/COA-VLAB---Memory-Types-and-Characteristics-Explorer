import {memories} from '../src/data.js';
import {filterMemories,sortMemories,toNanoseconds,scoreQuiz,recommend} from '../src/logic.js';
import assert from 'node:assert/strict';
const cases=[];function test(name,fn){try{fn();cases.push({name,ok:true})}catch(e){cases.push({name,ok:false,error:e.message})}}
test('all 11 entries include required fields and sources',()=>{assert.equal(memories.length,11);for(const m of memories){for(const k of ['id','name','category','subcategory','description','workingPrinciple','storageMechanism','accessTime','costPerBit','density','volatility','accessMethod','readWrite','endurance','refreshRequired','applications','advantages','disadvantages','distinguishing','sources'])assert.ok(m[k]!==undefined,`${m.id} missing ${k}`);assert.ok(m.sources.length)}});
test('combined filters intersect',()=>assert.deepEqual(filterMemories(memories,{family:'Flash Memory',volatility:'Non-volatile'}).map(x=>x.id),['nor','nand']));
test('access-time sorting is numeric and nulls last',()=>assert.deepEqual(sortMemories(memories,'accessTime').slice(0,3).map(x=>x.id),['sram','sdram','dram']));
test('unit conversion and null handling',()=>{assert.equal(toNanoseconds(2,'ms'),2e6);assert.equal(toNanoseconds(4,'µs'),4000);assert.equal(toNanoseconds(null,'ns'),null);assert.equal(sortMemories(memories,'accessTime').at(-1).id,'tape')});
test('quiz scoring counts exact matches',()=>assert.equal(scoreQuiz(['a','b','x'],[{answer:'a'},{answer:'b'},{answer:'c'}]),2));
test('recommendation matching exposes every selected rule',()=>{const r=recommend(memories,{volatility:'Non-volatile',access:'Sequential'});assert.deepEqual(r.filter(x=>x.match).map(x=>x.memory.id),['tape']);assert.equal(r[0].results.length,2)});
for(const c of cases)console.log(`${c.ok?'PASS':'FAIL'} ${c.name}${c.error?`: ${c.error}`:''}`);console.log(`${cases.filter(c=>c.ok).length}/${cases.length} checks passed`);if(cases.some(c=>!c.ok))process.exitCode=1;
