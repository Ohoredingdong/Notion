'use strict';
const {compareSourceObservation}=require('./research_forecast_source_observation_regression.cjs');
function runSourceObservationTests(compare){
  const row=(symbol,observed_until,received_at,extra={})=>({symbol,mode:"daily",observed_until,received_at,history_received:true,result:"response_received",...extra});
  const old=(rows)=>({run_id:"1",generated_at:"2026-12-02T12:00:00Z",source_attempts:rows});
  const next=(rows)=>({run_id:"2",generated_at:"2026-12-02T19:00:00Z",source_attempts:rows});
  const a="2026-12-02T06:30:00Z",b="2026-12-01T06:30:00Z",r1="2026-12-02T11:44:00Z",r2="2026-12-02T18:32:00Z";
  let n=0;
  function check(test,condition){if(!condition)throw Error(test);n++;}
  const status=(x,y)=>compare(old(x),next(y)).rows[0].status;
  check("backward day",status([row("KR",a,r1)],[row("KR",b,r2)])==="regressed");
  check("equal offset alias",status([row("KR",a,r1)],[row("KR","2026-12-02T15:30:00+09:00",r2)])==="unchanged");
  check("advance",status([row("KR",b,r1)],[row("KR",a,r2)])==="advanced");
  check("failed response unknown",status([row("KR",a,r1)],[row("KR",b,r2,{result:"rate_limit"})])==="unknown");
  check("missing group unknown",status([row("KR",a,r1)],[])==="unknown");
  check("invalid timezone unknown",status([row("KR",a,r1)],[row("KR","2026-12-01T06:30:00",r2)])==="unknown");
  check("invalid calendar unknown",status([row("KR",a,r1)],[row("KR","2026-11-31T06:30:00Z",r2)])==="unknown");
  check("future observation unknown",status([row("KR",a,r1)],[row("KR","2026-12-03T06:30:00Z",r2)])==="unknown");
  check("receipt after report unknown",status([row("KR",a,r1)],[row("KR",b,"2026-12-02T20:00:00Z")])==="unknown");
  check("non-increasing receipt unknown",status([row("KR",a,r1)],[row("KR",b,r1)])==="unknown");
  check("use latest observation not last attempt",status([row("KR",a,r1)],[row("KR",a,r2),row("KR",b,r2)])==="unchanged");
  check("invalid successful duplicate does not yield known",status([row("KR",a,r1)],[row("KR",a,r2),row("KR",null,r2)])==="unknown");
  check("separate modes",compare(old([row("KR",a,r1)]),next([row("KR",b,r2,{mode:"intraday"})])).counts.unknown===2);
  check("submillisecond regression",status([row("KR","2026-12-02T06:30:00.000002Z",r1)],[row("KR","2026-12-02T06:30:00.000001Z",r2)])==="regressed");
  let threw=false;try{compare(next([]),old([]))}catch{threw=true;}check("reversed order rejected",threw);
  threw=false;try{compare(old([]),{...next([]),run_id:"1"})}catch{threw=true;}check("same run rejected",threw);
  return n;
}
console.log(runSourceObservationTests(compareSourceObservation)+' controls passed');
