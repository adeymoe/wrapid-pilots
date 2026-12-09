(function(){
  var T=JSON.parse(document.getElementById("tour").textContent);
  var reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var mobile=function(){return window.innerWidth<=860};
  var steps=[],els=[];
  T.steps.forEach(function(s){var e=document.querySelector('[data-tour="'+s.id+'"]');if(e){steps.push(s);els.push(e)}});
  if(!steps.length)return;

  function el(tag,cls){var n=document.createElement(tag);if(cls)n.className=cls;return n}
  var rail=el("div","wg-rail"),fill=el("div","wg-rail-fill");rail.appendChild(fill);
  var dots=steps.map(function(s,i){var d=el("button","wg-dot");d.type="button";d.setAttribute("aria-label","Go to "+s.label);var sp=el("span");sp.textContent=s.label;d.appendChild(sp);d.onclick=function(){go(i,true)};rail.appendChild(d);return d});
  var orb=el("button","wg-orb");orb.type="button";orb.setAttribute("aria-label","Show the page guide");
  var card=el("div","wg-card hide");card.setAttribute("role","dialog");card.setAttribute("aria-label","Page guide");
  card.innerHTML='<div class="wg-head"><span class="wg-step"></span><button class="wg-close" type="button" aria-label="Minimise guide">Hide</button></div><p class="wg-title"></p><div class="wg-text" aria-live="polite"></div><div class="wg-actions"></div><div class="wg-progress"><i></i></div>';
  document.body.appendChild(rail);document.body.appendChild(card);document.body.appendChild(orb);
  var $s=card.querySelector(".wg-step"),$t=card.querySelector(".wg-title"),$x=card.querySelector(".wg-text"),$a=card.querySelector(".wg-actions"),$p=card.querySelector(".wg-progress i");

  var active=-1,lock=0,typer=null,thinkT=null,triggers=[];

  /* {#id} tokens are replaced with the live value of that element, so the guide reads out real numbers */
  function fillTokens(t){return t.replace(/\{#([A-Za-z0-9_-]+)\}/g,function(m,id){var n=document.getElementById(id);return n?n.textContent.trim():""})}

  function type(text){
    clearInterval(typer);clearTimeout(thinkT);$x.innerHTML="";$x.scrollTop=0;
    if(reduce){$x.textContent=text;return}
    $x.innerHTML='<span class="wg-think"><i></i><i></i><i></i></span>';
    thinkT=setTimeout(function(){
      var i=0,span=el("span"),cur=el("span","cur");$x.innerHTML="";$x.appendChild(span);$x.appendChild(cur);
      typer=setInterval(function(){
        i=Math.min(text.length,i+3);span.textContent=text.slice(0,i);$x.scrollTop=$x.scrollHeight;
        if(i>=text.length){clearInterval(typer);cur.remove()}
      },16);
    },420);
  }
  function show(){card.classList.remove("hide");orb.setAttribute("aria-expanded","true")}
  function hide(){card.classList.add("hide");orb.setAttribute("aria-expanded","false")}
  function btn(label,fn,ghost){var b=el("button","wg-btn"+(ghost?" ghost":""));b.type="button";b.textContent=label;b.onclick=fn;$a.appendChild(b)}

  function render(i){
    var s=steps[i];
    $s.textContent="Step "+(i+1)+" of "+steps.length;
    $t.textContent=s.title;$a.innerHTML="";$p.style.width=((i+1)/steps.length*100)+"%";
    type(fillTokens(s.text));
    if(i>0)btn("Back",function(){go(i-1,true)},true);
    if(i<steps.length-1)btn("Next",function(){go(i+1,true)});
  }
  function intro(){
    $s.textContent="Your guide";$t.textContent=T.intro.title;$a.innerHTML="";$p.style.width="0";
    type(fillTokens(T.intro.text));
    btn("Start the guided tour",function(){go(0,true)});
    show();
  }
  function go(i,scroll){
    active=i;
    els.forEach(function(e,k){e.classList.toggle("wg-on",k===i)});
    dots.forEach(function(d,k){d.classList.toggle("on",k===i);d.classList.toggle("done",k<i)});
    if(scroll){lock=Date.now()+1100;window.scrollTo({top:Math.max(0,triggers[i]-window.innerHeight*0.45+2),behavior:reduce?"auto":"smooth"})}
    render(i);show();
  }

  orb.onclick=function(){if(!card.classList.contains("hide"))hide();else{active<0?intro():(render(active),show())}};
  card.querySelector(".wg-close").onclick=hide;
  document.addEventListener("keydown",function(ev){if(ev.key==="Escape")hide()});

  /* Each step fires when the reading line (45% down the screen) passes its trigger point */
  var railTop=0,railH=1,target=0,cur=0;
  function layout(){
    var r=rail.getBoundingClientRect();railTop=r.top;railH=r.height;
    var max=document.documentElement.scrollHeight-window.innerHeight||1;
    triggers=els.map(function(e,k){var b=e.getBoundingClientRect();return b.top+window.scrollY+b.height*(steps[k].at||0)});
    for(var j=1;j<triggers.length;j++)if(triggers[j]<triggers[j-1]+140)triggers[j]=triggers[j-1]+140;
    triggers.forEach(function(t,k){var p=Math.min(1,Math.max(0,(t-window.innerHeight*0.45)/max));dots[k].style.top=(p*100)+"%"});
  }
  function onScroll(){
    var max=document.documentElement.scrollHeight-window.innerHeight||1,p=Math.min(1,window.scrollY/max);
    fill.style.height=(p*100)+"%";target=railTop+p*railH;
    if(Date.now()<lock)return;
    var line=window.scrollY+window.innerHeight*0.45,found=-1;
    for(var k=0;k<triggers.length;k++){if(triggers[k]<=line)found=k}
    if(window.scrollY+window.innerHeight>=document.documentElement.scrollHeight-4)found=triggers.length-1;
    if(found>-1&&found!==active)go(found,false);
  }
  function tick(){
    cur+=(target-cur)*(reduce?1:0.14);if(Math.abs(target-cur)<0.5)cur=target;
    if(!mobile()){orb.style.top=Math.round(cur-18)+"px";card.style.top=Math.round(Math.max(12,Math.min(window.innerHeight-card.offsetHeight-12,cur-30)))+"px"}
    requestAnimationFrame(tick);
  }
  window.addEventListener("resize",function(){layout();onScroll()});
  window.addEventListener("scroll",onScroll,{passive:true});
  window.addEventListener("load",function(){layout();onScroll()});
  setInterval(function(){if(lock&&Date.now()>lock){lock=0;onScroll()}},300);
  setInterval(layout,2000);
  layout();cur=target;tick();
  setTimeout(function(){layout();if(active<0)intro();onScroll()},800);
})();
