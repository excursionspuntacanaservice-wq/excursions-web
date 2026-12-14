// Anti-regreso 14-dic: ninguna redirección automática de idioma (EN->xx y ES->EN) puede mandar a una página que no existe (404).
// Ejecuta el <script> del <head> de cada página con un navegador simulado en cada idioma y comprueba el destino.
const fs=require('fs'),path=require('path'),vm=require('vm');
const ROOT=path.resolve(__dirname,'..');
const LANGS=['en-US','es-ES','fr-FR','pt-BR','de-DE','it-IT','pl-PL'];
const dirs=['','es','fr','de','pt','it','pl'];
let bad=[],n=0;
for(const d of dirs){
  const dir=path.join(ROOT,d);
  for(const f of fs.readdirSync(dir)){
    if(!f.endsWith('.html'))continue;
    const rel=(d?d+'/':'')+f;
    const head=fs.readFileSync(path.join(dir,f),'utf8').slice(0,6000);
    const m=head.match(/<script>(\/\*es2en\*\/)?\(function\(\)\{try\{(var n=navigator;)?if\(n?a?v?[\s\S]*?<\/script>/);
    const sm=head.match(/<head><meta charset="utf-8"><script>([\s\S]*?)<\/script>/);
    if(!sm)continue; n++;
    for(const lang of LANGS){
      let target=null;
      const loc={pathname:'/'+rel,search:'',hash:'',host:'excursionspuntacana.net',replace:u=>{target=u}};
      const ctx={navigator:{userAgent:'Mozilla/5.0 (iPhone)',languages:[lang],language:lang,webdriver:false},location:loc,document:{referrer:'https://chatgpt.com/'},sessionStorage:{setItem(){}}};
      try{vm.runInNewContext(sm[1],ctx)}catch(e){}
      if(!target)continue;
      let p=target.split(/[?#]/)[0]; if(p.endsWith('/'))p+='index.html';
      if(!fs.existsSync(path.join(ROOT,p)))bad.push(`${rel} [${lang}] -> ${p} (NO EXISTE)`);
    }
  }
}
console.log(`${n} páginas con redirección revisadas`);
if(bad.length){console.log(bad.join('\n'));console.log(bad.length+' destinos 404');process.exit(1)}
console.log('OK: todos los destinos existen');
