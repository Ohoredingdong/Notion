'use strict';
function diagnose(catalog, forecast) {
  function index(rows, marketField, symbolField) {
    const counts = new Map(); let invalid = 0;
    for (const row of rows) {
      const market = row?.[marketField], symbol = row?.[symbolField];
      if (!["KR","US"].includes(market) || typeof symbol !== "string" || !symbol || symbol.trim() !== symbol) { invalid++; continue; }
      const key = JSON.stringify([market,symbol]);
      counts.set(key,(counts.get(key)||0)+1);
    }
    return {counts,invalid};
  }
  const a=index(catalog.items,"country","symbol"), b=index(forecast.records,"market","catalog_symbol");
  const difference=(x,y)=>[...x.keys()].filter(k=>!y.has(k)).sort().map(k=>JSON.parse(k));
  const duplicates=x=>[...x.entries()].filter(([,v])=>v>1).sort(([k],[l])=>k<l?-1:k>l?1:0).map(([k,count])=>({identity:JSON.parse(k),count}));
  const missing=difference(a.counts,b.counts),extra=difference(b.counts,a.counts),catalogDuplicates=duplicates(a.counts),forecastDuplicates=duplicates(b.counts);
  return {catalogRows:catalog.items.length,forecastRows:forecast.records.length,matchedIdentities:a.counts.size-missing.length,missingForecastRecords:missing,extraForecastRecords:extra,catalogDuplicates,forecastDuplicates,invalidCatalogRows:a.invalid,invalidForecastRows:b.invalid,scopeAligned:!(missing.length||extra.length||catalogDuplicates.length||forecastDuplicates.length||a.invalid||b.invalid),missingRecordStatus:"not_accounted_for_in_snapshot",extraRecordStatus:"outside_current_catalog_scope",isPredictionOrDeliveryEvidence:false};
}
module.exports = {diagnose};
