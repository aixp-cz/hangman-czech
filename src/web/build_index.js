// Spuštění: node src/web/build_index.js  (z kořene projektu; z index.template.html + docs/engine.js + docs/data/words.json vyrobí docs/index.html)
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..', '..');
const docs = path.join(root, 'docs');
const tpl = fs.readFileSync(path.join(__dirname, 'index.template.html'), 'utf8');
const engine = fs.readFileSync(path.join(docs, 'engine.js'), 'utf8');
const words = JSON.parse(fs.readFileSync(path.join(docs, 'data', 'words.json'), 'utf8')).lists.common_hunspell;
if (engine.includes('</script')) throw new Error('engine.js obsahuje </script');
if (words.some(w => /[\s"\<]/.test(w))) throw new Error('slovo s nepovoleným znakem');
// funkce místo řetězce, aby se v náhradě nevykládalo $&
const out = tpl.replace('/*ENGINE*/', () => engine).replace('/*WORDS*/', () => words.join(' '));
fs.writeFileSync(path.join(docs, 'index.html'), out, 'utf8');
console.log('docs/index.html: ' + out.length + ' znaků, ' + words.length + ' slov');
