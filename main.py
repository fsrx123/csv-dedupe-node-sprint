"""Write entry.txt: a short Node program (main.mjs) that dedupes CSV rows."""

ENTRY = """// main.mjs: dedupe CSV; header once, first occurrence kept, whole lines.
import{readFileSync as read,writeFileSync as write,readdirSync,mkdirSync}from'node:fs';
const dedupe=text=>{
 const lines=text.split('\\n');
 if(lines.at(-1)==='')lines.pop();// single trailing empty line
 if(!lines.length)return'';
 const clean=l=>l.endsWith('\\r')?l.slice(0,-1):l;
 const seen=new Set(),out=[clean(lines[0])];
 for(let i=1;i<lines.length;i++){
  const row=clean(lines[i]);
  if(seen.size<seen.add(row).size)out.push(row);// first sight only
 }
 return out.join('\\n')+'\\n';
};
// id is not fixed: every /input/<id>.in -> /output/<id>.out
let files=[];
try{files=readdirSync('/input').filter(f=>f.endsWith('.in'))}catch{}
if(files.length){
 mkdirSync('/output',{recursive:true});
 for(const f of files)write('/output/'+f.slice(0,-3)+'.out',dedupe(read('/input/'+f,'utf8')));
}else process.stdout.write(dedupe(read(0,'utf8')));"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
