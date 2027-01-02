"use strict"
const $ = id => document.getElementById(id)
const form = $("options"), scene = $("scene"), answers = $("answers"), feedback = $("feedback")
const categories = ["Kõik","Sõnavara","Tähed ja sõnad","Laused ja lood"]
const games = [
  ["↔️","Vastandsõnad",1],["🤝","Sarnase tähendusega sõnad",1],["🧺","Mis ei sobi ritta?",1],
  ["🔤","Puuduv täht",2],["🥗","Tähesalat",2],["🧩","Silbipusle",2],["🔗","Liitsõnad",2],
  ["📝","Lausepusle",3],["🔍","Leia viga",3],["📖","Loe ja vasta",3],["⏳","Sündmuste järjekord",3],
  ["🎨","Loe ja tegutse",3],["🕵️","Sõnadetektiiv",1],["🧭","Sõnarägastik",2]
]
const colors = ["#d4f1e4","#dfeaff","#ffebbc","#ffdeda","#eae1ff"]
const words = Object.entries(vocabulary).flatMap(([theme,rows])=>rows.map(([parts,pic,clue])=>
  ({theme,parts:parts.split("-"),pic,clue,word:parts.replaceAll("-","")})))
let prefs={},game,round,firstTry,missed,finished,timer,hint,spoken,voice,deck=[]
const key="nutilend-keel-1"
for(const theme of Object.keys(vocabulary))form.elements.theme.add(new Option(theme))
try{prefs=JSON.parse(localStorage.getItem(key))||{}}catch{}
function restore(){
  for(const field of form.elements){
    if(field.type==="checkbox")field.checked=prefs[field.name]!==false
    if(field.tagName==="SELECT"&&Array.from(field.options).some(o=>o.value===prefs[field.name]))field.value=prefs[field.name]
  }
}
function configure(){
  prefs=Object.fromEntries(new FormData(form))
  for(const name of ["tips","voice"])prefs[name]=form.elements[name].checked
  document.body.className=prefs.font
}
restore()
configure()
$("prefs").onclick=()=>{restore();$("settings").showModal()}
$("cancel").onclick=()=>$("settings").close()
form.onsubmit=e=>{
  e.preventDefault()
  configure()
  try{localStorage.setItem(key,JSON.stringify(prefs))}catch{}
  $("settings").close()
}
const synth=window.speechSynthesis
function voices(){
  voice=synth?.getVoices().find(v=>v.localService&&/^et(-|$)/i.test(v.lang))
  $("voiceInfo").textContent=voice?"Kuulamiseks kasutan seadme eestikeelset häält.":"Ettelugemiseks on seadmes vaja eestikeelset kõnesünteesi häält."
  $("speak").hidden=!voice||!prefs.voice||!spoken||finished
}
voices()
synth?.addEventListener("voiceschanged",voices)
$("speak").onclick=()=>{
  synth.cancel()
  const msg=new SpeechSynthesisUtterance(spoken)
  msg.voice=voice
  msg.lang="et-EE"
  msg.rate=0.85
  synth.speak(msg)
}
function node(parent,tag,text="",className=""){
  const item=document.createElement(tag)
  item.textContent=text
  item.className=className
  parent.append(item)
  return item
}
function button(parent,label,fn){
  const b=node(parent,"button",label)
  b.type="button"
  b.onclick=fn
  return b
}
function shuffle(values){
  const arr=[...values]
  for(let i=arr.length-1;i>0;i--){
    const j=Math.floor(Math.random()*(i+1))
    ;[arr[i],arr[j]]=[arr[j],arr[i]]
  }
  return arr
}
function filter(index){
  Array.from($("filters").children).forEach((b,i)=>b.setAttribute("aria-pressed",i===index))
  Array.from($("games").children).forEach((b,i)=>b.hidden=!!index&&games[i][2]!==index)
}
categories.forEach((name,i)=>button($("filters"),name,()=>filter(i)))
games.forEach(([icon,name],i)=>{
  const tile=button($("games"),"",()=>start(i))
  tile.className="tile"
  tile.style.setProperty("--t",colors[(i+2*Math.floor(i/5))%5])
  node(tile,"span",icon).setAttribute("aria-hidden","true")
  node(tile,"strong",name)
})
filter(0)
$("example").onclick=()=>{
  let [task,answer]=prefs.level!=="1"&&harderExamples[game]||examples[game]
  if(game===7&&prefs.level==="3"){
    task="Kes? Mida ei tee? Millal? Kus?"
    answer="Laps ei mängi hommikul õues."
  }
  if(game===6&&prefs.type==="write"){
    task="Kirjuta liitsõna. Kott, kuhu paned pliiatsid."
    answer="pliiatsikott"
  }
  $("sample").textContent=task
  node($("sample"),"strong",answer)
  $("demo").showModal()
}
function stop(){
  clearTimeout(timer)
  synth?.cancel()
}
function home(){
  stop()
  $("menu").hidden=false
  $("play").hidden=true
  $("prefs").hidden=false
  $("games").children[game]?.focus()
}
$("home").onclick=$("leave").onclick=home
function start(i){
  game=i
  round=firstTry=0
  deck=[]
  $("menu").hidden=$("prefs").hidden=true
  $("play").hidden=false
  $("name").textContent=games[i][0]+" "+games[i][1]
  question()
}
function pick(pool){
  if(!deck.length)deck=shuffle(pool)
  return deck.pop()
}
function message(text,kind=""){
  feedback.className=kind
  feedback.textContent=text
}
function fail(text="Proovi veel!"){
  missed=true
  message("✗ "+text,"bad")
}
function done(solution){
  if(finished)return
  finished=true
  stop()
  if(!missed)firstTry++
  answers.inert=scene.inert=true
  $("progress").classList.add("earned")
  message("✓ Õige! "+solution,"good")
  $("example").hidden=$("undo").hidden=$("hint").hidden=$("speak").hidden=true
  const next=$("next")
  next.hidden=false
  next.textContent=round===+prefs.amount?"Vaata kokkuvõtet":"Järgmine ülesanne"
  next.focus()
  if(+prefs.delay)timer=setTimeout(advance,1000*prefs.delay)
}
function advance(){
  stop()
  if(round<+prefs.amount)return question()
  scene.replaceChildren()
  answers.replaceChildren()
  answers.className=""
  $("prompt").textContent="Tubli töö!"
  node(scene,"div","🏆","picture")
  message("Esimesel katsel õigesti: "+firstTry+" / "+round+".","good")
  $("next").textContent="Mängi uuesti"
  $("next").onclick=()=>start(game)
}
$("hint").onclick=()=>message("💡 "+hint)
function ask(prompt,extra="",help=""){
  $("prompt").textContent=prompt
  spoken=prompt+" "+extra
  hint=help
}
function cue(text){return node(scene,"div",text,"cue")}
function choose(values,solution,explanation=solution){
  for(const value of shuffle(values))button(answers,value,()=>value===solution?done(explanation):fail())
}
function typeAnswer(solution,explanation=solution){
  const entry=node(answers,"form","","row")
  const input=node(entry,"input")
  input.setAttribute("aria-label","Vastus")
  input.autocomplete="off"
  input.spellcheck=false
  input.required=true
  node(entry,"button","Kontrolli","primary")
  const letters=node(entry,"div","","row")
  for(const letter of "õäöü")button(letters,letter,()=>{
    input.setRangeText(letter,input.selectionStart,input.selectionEnd,"end")
    input.focus()
  })
  entry.onsubmit=e=>{
    e.preventDefault()
    if(input.value.trim().normalize().toLocaleLowerCase("et")===solution)done(explanation)
    else{fail("Kontrolli tähti.");input.select()}
  }
}
function puzzle(parts,complete,extras=[]){
  const tray=node(scene,"div","","tray")
  tray.setAttribute("aria-label","Sinu vastus")
  const mixed=shuffle([...parts,...extras])
  if(mixed.slice(0,parts.length).every((v,i)=>v===parts[i]))mixed.reverse()
  let placed=[]
  $("undo").hidden=false
  $("undo").onclick=()=>remove(placed.length-1)
  function remove(i){
    const removed=placed.splice(i,1)[0]
    removed.disabled=false
    render()
    removed.focus()
  }
  function render(){
    $("undo").disabled=!placed.length
    tray.replaceChildren()
    if(!placed.length)tray.textContent=game===4?"Vali esimene täht.":game===5?"Vali esimene silp.":game===6?"Vali liitsõna esimene osa.":game===7?"Vali esimene sõna.":"Vali esimene lause."
    placed.forEach((b,i)=>{
      const part=button(tray,b.textContent,()=>remove(i))
      part.setAttribute("aria-label","Võta tagasi: "+b.textContent)
    })
    message("")
    if(placed.length===parts.length){
      if(placed.every((b,i)=>b.textContent===parts[i]))done(complete)
      else{
        fail("Kontrolli oma valikut. Tagasivõtmiseks vajuta valitud osale.")
        tray.firstElementChild.focus()
      }
    }
  }
  for(const part of mixed){
    const b=button(answers,part,()=>{
      if(placed.length===parts.length)return message("Võta kõigepealt üks osa tagasi.")
      b.disabled=true
      placed.push(b)
      render()
      if(!finished)answers.querySelector("button:enabled")?.focus({preventScroll:true})
    })
  }
  render()
}
function wordPool(){
  let pool=words.filter(w=>prefs.theme==="Kõik"||w.theme===prefs.theme)
  if(game===5)pool=pool.filter(w=>w.parts.length>1)
  const easy=pool.filter(w=>w.word.length<=4)
  const advanced=pool.filter(w=>w.word.length>=5)
  return prefs.level==="1"&&easy.length>=3?easy:prefs.level==="3"&&advanced.length>=3?advanced:pool
}
function pictureGame(){
  const {word,parts,clue,pic}=pick(wordPool())
  node(scene,"div",pic,"picture").setAttribute("aria-hidden","true")
  node(scene,"p",clue)
  if(game===3){
    const pos=prefs.level==="1"?0:Math.floor(Math.random()*word.length)
    const letter=word[pos]
    ask("Milline täht on puudu?",clue,"Ütle sõna aeglaselt. Sõnas on "+word.length+" tähte.")
    cue(word.slice(0,pos)+"□"+word.slice(pos+1))
    const pool=shuffle([..."aeiouõäöübdfghjklmnprstv"].filter(c=>c!==letter))
    if(prefs.type==="write")typeAnswer(letter,word)
    else choose([letter,...pool.slice(0,+prefs.level+1)],letter,word)
  }else if(game===13){
    wordSearch(word)
  }else{
    ask(prefs.type==="write"?"Pane sõna kokku ja kirjuta see.":game===4?"Pane tähtedest kokku sõna.":"Pane silpidest kokku sõna.",clue,"Sõna algab nii: "+(game===4?word[0]:parts[0])+"…")
    const units=game===4?[...word]:parts
    const fillers=game===4?[..."aeiouõäöübdfghjklmnprstv"]:words.flatMap(w=>w.parts)
    const extraCount=prefs.level==="1"?0:+prefs.level-(game===4?1:0)
    const extras=shuffle([...new Set(fillers)].filter(x=>!units.includes(x))).slice(0,extraCount)
    if(extras.length){
      const detail="Kasuta "+units.length+(game===4?" tähte.":" silpi.")+" Kõiki pole vaja."
      node(scene,"p",detail)
      spoken+=" "+detail
    }
    if(prefs.type==="write"){
      const mixed=shuffle([...units,...extras])
      if(mixed.join("")===word)mixed.reverse()
      cue(mixed.join(" · "))
      typeAnswer(word)
    }else puzzle(units,word,extras)
  }
}
function wordSearch(word){
  const vertical=prefs.level!=="1"&&Math.random()<0.5
  const n=Math.max(word.length,+prefs.level+3)
  const offset=Math.floor(Math.random()*(n-word.length+1)),line=Math.floor(Math.random()*n)
  const cells=Array.from({length:n*n},()=> "AEIKLMNORSTU"[Math.floor(Math.random()*12)])
  if(prefs.font==="small")cells.forEach((v,i)=>cells[i]=v.toLowerCase())
  const upper=prefs.font==="small"?word:word.toUpperCase()
  for(let i=0;i<word.length;i++)cells[vertical?(offset+i)*n+line:line*n+offset+i]=upper[i]
  ask("Leia sõna „"+upper+"“. Vali tähed järjest "+(vertical?"ülevalt alla.":"vasakult paremale."), "","Alusta "+(line+1)+(vertical?". veerust.":". reast."))
  answers.className="grid"
  answers.style.setProperty("--n",n)
  const path=[]
  $("undo").hidden=false
  $("undo").disabled=true
  $("undo").onclick=()=>answers.children[path.at(-1)].click()
  cells.forEach((letter,i)=>{
    const b=button(answers,letter,()=>{
      if(path.at(-1)===i){
        path.pop()
        $("undo").disabled=!path.length
        b.setAttribute("aria-pressed","false")
        message("")
        return
      }
      const candidate=[...path,i]
      const fits=step=>candidate.every((v,k)=>v===candidate[0]+step*k)&&
        (step===1?candidate[0]%n+word.length<=n:candidate[0]+n*(word.length-1)<cells.length)&&
        [...upper].every((c,k)=>cells[candidate[0]+k*step]===c)
      if(!fits(1)&&!fits(n))return fail("Otsi sõna ühest reast või veerust.")
      path.push(i)
      $("undo").disabled=false
      b.setAttribute("aria-pressed","true")
      message(path.map(k=>cells[k]).join(""))
      if(path.length===word.length)done(word)
    })
    b.setAttribute("aria-pressed","false")
  })
}
function follow(){
  const shapes=[["●","ringi","ring"],["▲","kolmnurka","kolmnurk"],["■","ruutu","ruut"],["★","tähte","täht"]]
  const order=pick([[0,1,2],[0,2,3],[1,3,2],[2,3,0],[3,1,0],[1,0,3],[2,1,3],[3,2,1]]).slice(0,prefs.level==="1"?1:3)
  const prompt=["Puuduta ","Siis puuduta ","Lõpuks puuduta "]
  let text=order.map((v,i)=>prompt[i]+shapes[v][1]+".").join(" ")
  if(prefs.level==="3"){
    const [a,b,c]=order.map(v=>shapes[v][1])
    text="Enne kui puudutad "+b+", puuduta "+a+". Viimasena puuduta "+c+"."
  }
  ask(text,"","Mõtle, mida tuleb teha kõigepealt.")
  answers.className="shapes"
  let index=0
  for(const v of shuffle([0,1,2,3])){
    const b=button(answers,shapes[v][0],()=>{
      if(v!==order[index])return fail("Loe juhist veel kord.")
      b.className="picked"
      b.disabled=true
      index++
      if(index===order.length)done(order.map(x=>shapes[x][0]).join(" → "))
      else message("✓ Jätka!")
    })
    b.setAttribute("aria-label",shapes[v][2])
  }
}
function question(){
  stop()
  round++
  missed=finished=false
  $("progress").classList.remove("earned")
  $("progress").textContent="★ "+round+" / "+prefs.amount
  $("example").hidden=false
  $("undo").hidden=true
  $("next").hidden=true
  $("next").onclick=advance
  answers.inert=scene.inert=false
  answers.className=""
  answers.replaceChildren()
  scene.replaceChildren()
  message("")
  const count=+prefs.level+1
  if(game===0||game===1){
    const [word,answer,...others]=pick(game?similar:opposites)
    ask(game?"Leia sarnase tähendusega sõna.":"Leia vastandsõna.",word,"Vastus algab tähega "+answer[0].toUpperCase()+".")
    cue(word)
    const pair=word+(game?" ≈ ":" ↔ ")+answer
    if(prefs.level==="1")choose([answer,others[0]],answer,pair)
    else for(const value of shuffle([answer,...others])){
      button(answers,value,()=>{
        if(value!==answer)return fail()
        const [q,a,...rest]=usage[answer]
        answers.replaceChildren()
        scene.replaceChildren()
        cue(pair)
        ask(q,"","Loe kõik vastused läbi ja mõtle sõna „"+answer+"“ tähendusele.")
        message("✓ Leidsid sõnapaari.")
        choose([a,...rest],a,pair)
        $("prompt").focus()
      })
    }
  }else if(game===2){
    const [group,...items]=pick(groups)
    const odd=items.pop()
    ask("Milline neist ei ole "+group+"?","", "Vastus algab tähega "+odd[0].toUpperCase()+".")
    choose([odd,...items.slice(0,count)],odd,odd[0].toUpperCase()+odd.slice(1)+" ei ole "+group+".")
  }else if([3,4,5,13].includes(game))pictureGame()
  else if(game===6){
    const [first,second,clue]=pick(compounds)
    ask("Moodusta liitsõna.",clue,"Teine osa algab tähega "+second[0].toUpperCase()+".")
    node(scene,"p",clue)
    if(prefs.level==="1")cue(first+" + ?")
    if(prefs.type==="write"){
      node(scene,"p","Kirjuta terve liitsõna.")
      typeAnswer(first+second)
    }else if(prefs.level!=="1"){
      ask("Vali kaks osa ja moodusta liitsõna.",clue,"Esimene osa algab tähega "+first[0].toUpperCase()+".")
      const extras=shuffle(compounds.filter(row=>row[0]!==first)).slice(0,+prefs.level-1).flatMap(row=>row.slice(0,2))
      puzzle([first,second],first+second,extras)
    }else{
      const options=shuffle(compounds.map(row=>row[1]).filter(x=>x!==second))
      choose([second,...options.slice(0,count)],second,first+second)
    }
  }else if(game===7||game===8){
    const i=pick(sentences.map((_,i)=>i))
    const row=sentences[i],sentence=row.join(" ")+"."
    if(game===7){
      ask("Koosta lause. Kes? Mida teeb? Kus?","","Alusta sõnaga „"+row[0]+"“.")
      if(prefs.level==="1")puzzle(row,sentence)
      else{
        const time=shuffle(["hommikul","päeval","õhtul"])[0]
        const parts=[row[0],row[1],time,row[2]]
        if(prefs.level==="3")parts.splice(1,1,"ei",row[1].replace(/(vad|b)$/,""))
        ask(prefs.level==="3"?"Koosta eitav lause. Kes? Mida ei tee? Millal? Kus?":"Koosta lause. Kes? Mida teeb? Millal? Kus?","","Alusta sõnaga „"+row[0]+"“.")
        puzzle(parts,parts.join(" ")+".")
      }
    }else{
      const bad=[row[0],mistakes[i],row[2]]
      ask("Milline sõna on lauses vales vormis?",bad.join(" ")+".","Kontrolli, kas tegusõna sobib tegijate arvuga.")
      cue(bad.join(" ")+".")
      shuffle([0,1,2]).forEach(j=>button(answers,bad[j],()=>{
        if(j!==1)return fail("Leia sõna, mis näitab tegevust.")
        function repaired(){
          scene.replaceChildren()
          cue(sentence)
          done(mistakes[i]+" → "+row[1])
        }
        if(prefs.level==="1")return repaired()
        scene.replaceChildren()
        answers.replaceChildren()
        const gap=row[0]+" □ "+row[2]+"."
        cue(gap)
        ask("Vali lausesse sobiv sõnavorm.",gap,"Kas tegutsejaid on üks või mitu?")
        message("")
        const stem=row[1].replace(/(vad|b)$/,"")
        for(const v of shuffle([row[1],stem+"n",stem+"d",mistakes[i]].slice(0,+prefs.level+1))){
          button(answers,v,()=>v===row[1]?repaired():fail("Loe lause valitud sõnaga uuesti läbi."))
        }
        answers.firstElementChild.focus()
      }))
    }
  }else if(game===9||game===10){
    const storyIndex=pick(stories.map((_,i)=>i))
    const [events,short,long]=stories[storyIndex]
    if(game===9){
      const story=events.slice(0,+prefs.length).join(" ")
      const several=prefs.length==="3"&&prefs.level!=="1"
      const questions=several?[short,connections[storyIndex]]:[prefs.length==="3"&&round%2?long:short]
      if(several&&prefs.level==="3")questions.splice(1,0,long)
      node(scene,"p",story,"reading")
      const responses=[]
      function readNext(){
        const [q,a,...other]=questions[responses.length]
        ask(q,story,q===short[0]?"Otsi vastust esimesest lausest.":"Mõtle, mis juhtus alguses ja mis pärast.")
        answers.replaceChildren()
        for(const value of shuffle([a,...other.slice(0,count-1)])){
          button(answers,value,()=>{
            if(value!==a)return fail("Loe lugu veel kord.")
            responses.push(a)
            if(responses.length===questions.length)return done(responses.join(" • "))
            message("✓ Loe järgmist küsimust.")
            readNext()
            $("prompt").focus()
          })
        }
      }
      readNext()
    }else{
      ask("Mis juhtus kõigepealt? Vali laused järjekorras.","","Esimene sündmus: "+events[0])
      puzzle(events,"Sündmused on õiges järjekorras.")
    }
  }else if(game===11)follow()
  else{
    const [clue,a,...other]=pick(detectives)
    ask("Kellest või millest on jutt?",clue,"Vastus algab tähega "+a[0].toUpperCase()+".")
    node(scene,"p",clue,"reading")
    choose([a,...other.slice(0,count-1)],a)
  }
  $("hint").hidden=!prefs.tips||!hint
  voices()
  $("prompt").focus({preventScroll:true})
  window.scrollTo(0,0)
}
