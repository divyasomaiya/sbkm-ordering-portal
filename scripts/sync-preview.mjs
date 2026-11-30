import {copyFileSync} from 'node:fs';copyFileSync('src/app.mjs','public/app.mjs');copyFileSync('src/style.css','public/style.css');console.log('Local preview synced.');
