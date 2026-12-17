const fs=require('fs'),p='./';
let js=require('esbuild').buildSync({entryPoints:['viewer.js'],bundle:true,write:false,minify:true}).outputFiles[0].text
fs.writeFileSync(p+'Pixart.html',fs.readFileSync('template.html','utf8').replace(/\r\n/g,'\n').replace('MODEL',()=>fs.readFileSync(p+'Pixart.glb').toString('base64')).replace('JSFILE',()=>js))
