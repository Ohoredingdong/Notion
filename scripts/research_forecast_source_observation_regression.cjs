'use strict';
function compareSourceObservation(previous,current) {
  // Diagnostic only. No mutation, no provider or forecast validity claim.
  function stamp(s) {
    if(typeof s!=="string")return null;
    const m=/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.(\d{1,9}))?(Z|[+-]\d{2}:\d{2})$/.exec(s);
    if(!m)return null;
    const [year,month,day,hour,min,sec]=m.slice(1,7).map(Number);
    if(year<1000||month<1||month>12||day<1||hour>23||min>59||sec>59)return null;
    const t=Date.UTC(year,month-1,day,hour,min,sec),d=new Date(t);
    if(d.getUTCFullYear()!==year||d.getUTCMonth()!==month-1||d.getUTCDate()!==day)return null;
    let offset=0;
    if(m[8]!=="Z"){const h=Number(m[8].slice(1,3)),n=Number(m[8].slice(4));if(h>23||n>59)return null;offset=(m[8][0]==="-"?-1:1)*(h*60+n);}
    return BigInt(t-offset*60000)*1000000n+BigInt((m[7]??"").padEnd(9,"0"));
  }
  const pg=stamp(previous?.generated_at),cg=stamp(current?.generated_at);
  if(pg===null||cg===null||cg<=pg||!previous?.run_id||!current?.run_id||String(previous.run_id)===String(current.run_id)||!Array.isArray(previous.source_attempts)||!Array.isArray(current.source_attempts))throw new Error("distinct_ordered_source_reports_required");
  function groups(report,generated){
    const map=new Map();
    for(const row of report.source_attempts){
      if(typeof row?.symbol!=="string"||!row.symbol.trim()||!["daily","intraday"].includes(row.mode))continue;
      const k=JSON.stringify([row.symbol,row.mode]);
      if(!map.has(k))map.set(k,{best:null,invalid:false});
      const x=map.get(k);
      if(row.history_received!==true||row.result!=="response_received")continue;
      const o=stamp(row.observed_until),r=stamp(row.received_at);
      if(o===null||r===null||o>r||r>generated){x.invalid=true;continue;}
      if(!x.best||o>x.best.o||(o===x.best.o&&r>x.best.r))x.best={o,r,observed_until:row.observed_until,received_at:row.received_at};
    }
    return map;
  }
  const a=groups(previous,pg),b=groups(current,cg),rows=[];
  for(const k of [...new Set([...a.keys(),...b.keys()])].sort()){
    const [symbol,mode]=JSON.parse(k),x=a.get(k),y=b.get(k),u=x?.best,v=y?.best;
    let status="unknown";
    if(u&&v&&!x.invalid&&!y.invalid&&v.r>u.r)status=v.o<u.o?"regressed":v.o===u.o?"unchanged":"advanced";
    rows.push({symbol,mode,status,previous_observed_until:u?.observed_until??null,current_observed_until:v?.observed_until??null,previous_received_at:u?.received_at??null,current_received_at:v?.received_at??null,delta_seconds:status==="unknown"?null:Number(v.o-u.o)/1e9});
  }
  const counts={regressed:0,unchanged:0,advanced:0,unknown:0};
  for(const row of rows)counts[row.status]++;
  return {previous_run:String(previous.run_id),current_run:String(current.run_id),counts,rows,scope:"reported_observation_time_only_not_exchange_authentication"};
}
module.exports = {compareSourceObservation};
