// 실행: node .claude/skills/news-carousel/new.js <템플릿> <폴더이름>
// 템플릿을 레포 루트의 새 폴더로 복사한다. 이미 있는 폴더는 덮어쓰지 않는다.
const fs = require('fs');
const path = require('path');

const [name, slug] = process.argv.slice(2);
const names = fs.readdirSync(path.join(__dirname, 'templates')).map(f => path.basename(f, '.html'));
if (!names.includes(name) || !/^[\w가-힣-]+$/.test(slug || '')) {
  console.error(`사용법: new.js <${names.join('|')}> <폴더이름>`);
  process.exit(1);
}
const dir = path.resolve(__dirname, '../../..', slug);
if (fs.existsSync(dir)) {
  console.error('이미 있는 폴더입니다: ' + dir);
  process.exit(1);
}
fs.mkdirSync(dir);
const html = fs.readFileSync(path.join(__dirname, 'templates', name + '.html'), 'utf8')
  .replace('href="../base.css"', 'href="../.claude/skills/news-carousel/base.css"');
fs.writeFileSync(path.join(dir, 'slides.html'), html);
console.log(path.join(dir, 'slides.html'));
