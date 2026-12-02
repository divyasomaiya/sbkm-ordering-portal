// Read-only smoke checks for a deployed SBKM instance. No real orders or accounts are created.
import assert from 'node:assert/strict';
const arg=process.argv[2]||'https://sbkm-demo.yapxyz19.workers.dev';const origin=new URL(arg).origin;if(!origin.startsWith('https://'))throw Error('Use an HTTPS deployment URL.');
async function check(path,expected=200){const r=await fetch(origin+path,{redirect:'manual',cache:'no-store'});console.log(path,'HTTP',r.status);if([301,302,303,307,308].includes(r.status))throw Error('Redirected; if Cloudflare Access protects this site, verify through an authorized browser instead.');assert.equal(r.status,expected);return r;}
const health=await(await check('/api/health')).json();assert.equal(health.version,'0.2.2');assert.equal(health.ok,true);assert.equal(health.migration,'004 applied');console.log('D1 migration verified.');
const c=await(await check('/api/catalogue')).json();console.log('Catalogue:',c.categories.length,'categories,',c.products.length,'visible listings,',c.products.reduce((n,p)=>n+p.variants.length,0),'visible variants');
const b=c.products.filter(p=>/badiyan/i.test(p.name));assert.ok(b.length&&b.every(p=>p.aliases.toLowerCase().includes('star anise')),'Star Anise alias missing');
if(c.settings.pricing_mode==='hidden')assert.ok(c.products.every(p=>p.variants.every(v=>!Object.hasOwn(v,'price_paise'))),'Hidden prices exposed');
await check('/api/staff/orders',401);await check('/api/buyer/orders',401);await check('/sbkm');await check('/privacy-policy');await check('/media/bk-logo.webp');
console.log('Read-only cloud checks passed. Owner initialization, actual login, checkout, photos and notifications require separate tests.');
