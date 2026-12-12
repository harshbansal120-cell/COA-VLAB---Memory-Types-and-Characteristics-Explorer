export function filterMemories(data, f={}) { return data.filter(m => {
 const parentName=data.find(x=>x.id===m.parentId)?.name||'';
 const text=[m.name,m.category,m.subcategory,m.description,m.workingPrinciple,m.storageMechanism,m.parentId,parentName,...(m.aliases||[]),...(m.applications||[])].join(' ').toLowerCase();
 return (!f.query||text.includes(f.query.toLowerCase()))&&(!f.volatility||m.volatility===f.volatility)&&(!f.access||m.accessMethod.type===f.access)&&(!f.family||m.category===f.family)&&(!f.density||m.density.category===f.density)&&(!f.cost||m.costPerBit.category===f.cost)&&(!f.entityKind||m.entityKind===f.entityKind)&&(!f.maturity||m.maturity===f.maturity)&&(!f.rewrite||(f.rewrite==='Read only'?m.readWrite.write===false:m.readWrite.write===true||m.readWrite.write==='Once'));
 }); }
export function sortMemories(data, key='name', direction='asc') { const sign=direction==='desc'?-1:1; return [...data].sort((a,b)=>{let x,y;if(key==='accessTime'){x=a.accessTime.value;y=b.accessTime.value;if(x==null)return y==null?0:1;if(y==null)return -1;} else if(key==='density'){x={Low:1,Medium:2,High:3}[a.density.category];y={Low:1,Medium:2,High:3}[b.density.category];} else if(key==='cost'){x={Low:1,Medium:2,High:3}[a.costPerBit.category];y={Low:1,Medium:2,High:3}[b.costPerBit.category];} else {x=a.name.toLowerCase();y=b.name.toLowerCase();} return (x<y?-1:x>y?1:0)*sign;}); }
export function toNanoseconds(value, unit) { if(value==null)return null; return value*({ns:1,'us':1e3,us:1e3,ms:1e6,s:1e9}[unit]??NaN); }
export function compareCompatibility(a,b,metric='time') {
 if(!a||!b)return {comparable:false,reason:'Select two entries to assess this metric.'};
 if(a.entityKind!==b.entityKind)return {comparable:false,reason:`${a.name} is ${a.entityKind}; ${b.name} is ${b.entityKind}. They describe different entity classes, so a direct numerical comparison is not meaningful.`};
 if(metric==='time'&&(a.accessTime.value==null||b.accessTime.value==null))return {comparable:false,reason:'One or both entries have no sourced, comparable scalar latency. Access depends on implementation, position, interface or workload.'};
 if(metric==='endurance')return {comparable:false,reason:'Endurance measures differ by technology (for example flash program/erase cycles versus service life or no cycle rating). Compare the profile explanations.'};
 if(['cost','density'].includes(metric)&&(!a[metric==='cost'?'costPerBit':'density'].category||!b[metric==='cost'?'costPerBit':'density'].category))return {comparable:false,reason:'At least one entry has no comparable qualitative value; product capacity and cell density are also different measures.'};
 return {comparable:true,reason:'Compare with the stated scope and implementation caveats; values may represent different interface or product contexts.'};
}
export function countBy(data,key) {
 return data.reduce((counts,item)=>{const value=key(item);counts[value]=(counts[value]||0)+1;return counts;},{});
}
export function scoreQuiz(answers, questions) { return questions.reduce((n,q,i)=>n+(answers[i]===q.answer?1:0),0); }
function recommendationDetail(memory,key,match,requirement){
 if(key==='volatility'){const phrase=memory.volatility==='Volatile'?'it needs power to retain its state':memory.volatility==='Non-volatile'?'it retains data without power':'its retention behavior depends on implementation';if(match)return `${memory.name} is ${memory.volatility.toLowerCase()}; ${phrase}.`;if(memory.volatility==='Volatile'||memory.volatility==='Non-volatile')return `${memory.name} is ${memory.volatility.toLowerCase()}, but the selected requirement is ${requirement.toLowerCase()} storage; ${phrase}.`;return `${memory.name} has implementation-dependent volatility, so it cannot be confirmed against the ${requirement.toLowerCase()} retention requirement.`;}
 if(key==='access')return match?`${memory.name} uses ${memory.accessMethod.type.toLowerCase()} access. ${memory.accessMethod.explanation}`:`The requirement is ${requirement.toLowerCase()} access; ${memory.name} uses ${memory.accessMethod.type.toLowerCase()} access. ${memory.accessMethod.explanation}`;
 if(key==='frequentWrites'){
  if(match)return `${memory.name} supports repeated writes. ${memory.readWrite.erase} Endurance: ${memory.endurance.display}. Check the workload and device rating before assuming it suits continuous high-write use.`;
  if(memory.name==='PROM')return 'PROM is one-time programmable; a programmed value cannot be erased for another write.';
  if(memory.name==='EPROM')return 'EPROM needs a whole-chip ultraviolet erase, usually out of circuit, so repeated updates are impractical.';
  return `${memory.name} does not meet the lab write rule. ${memory.readWrite.erase} Endurance: ${memory.endurance.display}.`;
 }
 if(key==='highDensity')return match?`${memory.name} is classified as high density: ${memory.density.display}.`:memory.density.category?`${memory.name} is classified as ${memory.density.category.toLowerCase()} density (${memory.density.display}), below the selected high-density requirement.`:`${memory.name} has no comparable density classification, so it cannot be confirmed against the selected requirement.`;
 if(key==='fastRandomRead'){
  if(match)return `${memory.name} provides random access with a representative access time of ${memory.accessTime.display}, within the lab's under 1 us guideline.`;
  if(memory.accessMethod.type!=='Random')return `${memory.name} uses ${memory.accessMethod.type.toLowerCase()} access, so it does not meet the fast random-read requirement. ${memory.accessMethod.explanation}`;
  if(memory.accessTime.value==null)return `No numeric access-time value is available for ${memory.name}; its retrieval time depends on position and cannot be confirmed below 1 us.`;
  return `The representative access time for ${memory.name} is ${memory.accessTime.display}, which does not meet the lab's under 1 us guideline.`;
 }
 if(key==='rewriting'){
  if(match)return `${memory.name} supports read and write operations. ${memory.readWrite.erase}`;
  if(memory.readWrite.write==='Once')return 'PROM is one-time programmable, so it cannot be rewritten after its initial programming.';
  return `${memory.name} is read-only in this classification and does not support rewriting.`;
 }
 if(key==='application'){
  const names={cache:'CPU cache',main:'main memory',firmware:'firmware storage',archive:'archival storage',portable:'portable mass storage'};
  const typical=memory.applications.join(', ');
  return match?`${memory.name} is listed for ${typical}, which fits the selected ${names[requirement]||requirement} role.`:`${memory.name} is listed for ${typical}; those typical uses do not match the selected ${names[requirement]||requirement} role.`;
 }
 return `${memory.name} ${match?'meets':'does not meet'} this selected rule.`;
}
export function recommend(data,requirements={}){
 const criteria=[];
 if(requirements.volatility)criteria.push(['volatility','Data retention',m=>m.volatility===requirements.volatility,requirements.volatility]);
 if(requirements.access)criteria.push(['access','Access method',m=>m.accessMethod.type===requirements.access,requirements.access]);
 if(requirements.frequentWrites)criteria.push(['frequentWrites','Convenient repeated updates',m=>m.readWrite.write===true&&!['EPROM','PROM'].includes(m.name),true]);
 if(requirements.highDensity)criteria.push(['highDensity','High density',m=>m.density.category==='High',true]);
 if(requirements.fastRandomRead)criteria.push(['fastRandomRead','Fast random reads (under 1 us)',m=>m.accessMethod.type==='Random'&&m.accessTime.value!=null&&m.accessTime.value<1000,true]);
 if(requirements.rewriting)criteria.push(['rewriting','Must be rewritable',m=>m.readWrite.write===true,true]);
 const appMap={cache:['sram'],main:['dram','sdram'],firmware:['nor','rom','eprom','eeprom'],archive:['tape','disk'],portable:['nand']};
 if(requirements.application)criteria.push(['application','Typical application',m=>appMap[requirements.application]?.includes(m.id)??true,requirements.application]);
 return data.map(memory=>{
  const results=criteria.map(([key,label,test,requirement])=>{const match=test(memory);return {key,label,match,explanation:recommendationDetail(memory,key,match,requirement)}});
  const passed=results.filter(result=>result.match).length;
  return {memory,score:results.length?passed/results.length:1,match:passed===results.length,results,reason:results.length?`${passed} of ${results.length} selected rules match.`:'No requirements selected.'};
 }).sort((a,b)=>Number(b.match)-Number(a.match)||b.score-a.score||a.memory.name.localeCompare(b.memory.name));
}

