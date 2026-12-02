// Configure only SBKM demo. Does not contact Cloudflare or create resources.
import {existsSync,readFileSync,writeFileSync,copyFileSync} from 'node:fs';
const file='wrangler.jsonc',argv=process.argv.slice(2),arg=key=>{const i=argv.indexOf(key);return i<0?undefined:argv[i+1]};
let c;
if(existsSync(file)){
 try{c=JSON.parse(readFileSync(file,'utf8'))}catch{throw Error('Existing wrangler.jsonc is not plain JSON. No changes made. Add the paths in the upgrade guide manually.')}
 if(c.name!=='sbkm-demo'||!c.d1_databases?.some(x=>x.binding==='DB'&&x.database_name==='sbkm-demo')||!c.r2_buckets?.some(x=>x.binding==='MEDIA'&&x.bucket_name==='sbkm-demo'))throw Error('Existing configuration is not the known SBKM demo. No changes made.');
 const stamp=new Date().toISOString().replaceAll(':','-');copyFileSync(file,`wrangler.jsonc.${stamp}.bak`);
}else{
 const id=arg('--database-id');if(!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(id||''))throw Error('No wrangler.jsonc. Supply --database-id with your verified D1 UUID.');
 c={$schema:'node_modules/wrangler/config-schema.json',name:'sbkm-demo',main:'server/worker.mjs',compatibility_date:'2026-11-30',compatibility_flags:['nodejs_compat'],assets:{directory:'./dist',binding:'ASSETS',not_found_handling:'single-page-application',run_worker_first:[]},d1_databases:[{binding:'DB',database_name:'sbkm-demo',database_id:id}],r2_buckets:[{binding:'MEDIA',bucket_name:'sbkm-demo'}],vars:{PUBLIC_ORIGIN:'https://sbkm-demo.yapxyz19.workers.dev'}};
}
const binding=c.d1_databases.find(x=>x.binding==='DB');if(!/^[0-9a-f-]{36}$/i.test(binding.database_id||''))throw Error('Invalid database UUID; no changes made.');
c.compatibility_flags=[...new Set([...(c.compatibility_flags||[]),'nodejs_compat'])];
if(!c.assets||c.assets.binding!=='ASSETS')throw Error('ASSETS binding missing. No changes made.');
const paths=['/api/*','/media/*','/sbkm','/sbkm/*','/track-order','/my-orders','/login','/checkout','/confirmation','/my-account','/addresses','/delete-account'];
if(c.assets.run_worker_first!==true)c.assets.run_worker_first=[...new Set([...(Array.isArray(c.assets.run_worker_first)?c.assets.run_worker_first:[]),...paths])];
const origin=arg('--origin');if(origin){const u=new URL(origin);if(u.protocol!=='https:'||u.pathname!=='/'||u.search||u.hash)throw Error('Origin must be an HTTPS host without a path');c.vars={...c.vars,PUBLIC_ORIGIN:u.origin}}
writeFileSync(file,JSON.stringify(c,null,2)+'\n');console.log('Prepared local wrangler.jsonc for sbkm-demo. Existing bindings retained. No secrets created or changed. Do not commit this file.');
