
(function(){
  var T=JSON.parse(document.getElementById("tour").textContent);
  var reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var mobile=function(){return window.innerWidth<=860};
  var secs=T.steps.map(function(s){return document.querySelector('[data-tour="'+s.id+'"]')});
  var steps=T.steps.filter(function(s,i){return secs[i]});secs=secs.filter(Boolean);
  if(!steps.length)return;
  secs.forEach(function(el){var m=document.createElement("i");m.className="wg-mark";m.setAttribute("aria-hidden","true");el.insertBefore(m,el.firstChild)});

  function el(tag,cls,html){var n=document.createElement(tag);if(cls)n.className=cls;if(html!=null)n.innerHTML=html;return n}
  var rail=el("div","wg-rail"),fill=el("div","wg-rail-fill");rail.appendChild(fill);
  var dots=steps.map(function(s,i){var d=el("button","wg-dot");d.type="button";d.setAttribute("aria-label","Go to "+s.label);var sp=el("span");sp.textContent=s.label;d.appendChild(sp);d.onclick=function(){go(i,true)};rail.appendChild(d);return d});
  var orb=el("button","wg-orb");orb.type="button";orb.setAttribute("aria-label","Open the page guide");
  var card=el("div","wg-card hide");card.setAttribute("role","dialog");card.setAttribute("aria-label","Page guide");
  card.innerHTML='<div class="wg-head"><span class="wg-step"></span><button class="wg-close" type="button" aria-label="Minimise guide">Hide</button></div><p class="wg-title"></p><p class="wg-text" aria-live="polite"></p><div class="wg-actions"></div><div class="wg-progress"><i></i></div>';
  document.body.appendChild(rail);document.body.appendChild(card);document.body.appendChild(orb);
  var $s=card.querySelector(".wg-step"),$t=card.querySelector(".wg-title"),$x=card.querySelector(".wg-text"),$a=card.querySelector(".wg-actions"),$p=card.querySelector(".wg-progress i");

  var lock=0,started=false,active=-1,open=false,minimised=false,touring=false,typer=null,hideTimer=null,hover=false;
  card.addEventListener("mouseenter",function(){hover=true;clearTimeout(hideTimer)});
  card.addEventListener("mouseleave",function(){hover=false;schedule()});

  function button(label,fn,ghost){var b=el("button","wg-btn"+(ghost?" ghost":""));b.type="button";b.textContent=label;b.onclick=fn;$a.appendChild(b);return b}
  function type(text,done){
    clearInterval(typer);$x.innerHTML="";
    if(reduce){$x.textContent=text;done&&done();return}
    $x.innerHTML='<span class="wg-think"><i></i><i></i><i></i></span>';
    setTimeout(function(){
      var i=0,span=el("span"),cur=el("span","cur");$x.innerHTML="";$x.appendChild(span);$x.appendChild(cur);
      typer=setInterval(function(){i+=2;span.textContent=text.slice(0,i);if(i>=text.length){clearInterval(typer);cur.remove();done&&done()}},16);
    },520);
  }
  function show(){open=true;card.classList.remove("hide");orb.setAttribute("aria-expanded","true")}
  function hide(){open=false;card.classList.add("hide");orb.setAttribute("aria-expanded","false");clearTimeout(hideTimer)}
  function schedule(){clearTimeout(hideTimer);if(touring||hover||mobile())return;hideTimer=setTimeout(function(){if(!hover&&!touring)hide()},11000)}

  function render(i){
    var s=steps[i];
    $s.textContent=(i+1)+" of "+steps.length+" · "+s.label;
    $t.textContent=s.title;$a.innerHTML="";$p.style.width=((i+1)/steps.length*100)+"%";
    type(s.text,schedule);
    if(i>0)button("Back",function(){touring=true;go(i-1,true)},true);
    if(i<steps.length-1)button(touring?"Next":"Take the tour",function(){touring=true;go(i+1,true)});
    else button("Finish",function(){touring=false;hide()});
  }
  function intro(){
    $s.textContent="Your guide";$t.textContent=T.intro.title;$a.innerHTML="";$p.style.width="0";
    type(T.intro.text);
    button("Take the tour",function(){started=true;touring=true;go(0,true)});
    button("I’ll explore",function(){started=true;hide()},true);
    show();
  }
  function go(i,scroll){
    active=i;secs.forEach(function(s,k){s.classList.toggle("wg-on",k===i)});
    dots.forEach(function(d,k){d.classList.toggle("on",k===i);d.classList.toggle("done",k<i)});
    if(scroll){lock=Date.now()+1100;var y=secs[i].getBoundingClientRect().top+window.scrollY-60;window.scrollTo({top:y,behavior:reduce?"auto":"smooth"})}
    if(scroll||(started&&!minimised)){minimised=false;render(i);show()}
  }

  orb.onclick=function(){started=true;if(open){hide();minimised=true}else{minimised=false;active<0?intro():(render(active),show())}};
  card.querySelector(".wg-close").onclick=function(){hide();minimised=true;touring=false};
  document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&open){hide();minimised=true;touring=false}});

  /* Position rail dots, follow scroll */
  var railTop=0,railH=1,target=0,cur=0;
  function layout(){
    var r=rail.getBoundingClientRect();railTop=r.top;railH=r.height;
    var max=document.documentElement.scrollHeight-window.innerHeight||1;
    secs.forEach(function(s,k){var p=Math.min(1,Math.max(0,(s.getBoundingClientRect().top+window.scrollY-60)/max));dots[k].style.top=(p*100)+"%"});
  }
  function onScroll(){
    var max=document.documentElement.scrollHeight-window.innerHeight||1,p=Math.min(1,window.scrollY/max);
    fill.style.height=(p*100)+"%";target=railTop+p*railH;
    var mid=window.innerHeight*0.42,found=-1;
    secs.forEach(function(s,k){var r=s.getBoundingClientRect();if(r.top<=mid&&r.bottom>mid)found=k});
    if(found>-1&&found!==active&&Date.now()>lock){
      if(touring&&Math.abs(found-active)>1)touring=false;
      go(found,false);
    }
  }
  function tick(){
    cur+= (target-cur)*(reduce?1:0.14);if(Math.abs(target-cur)<0.5)cur=target;
    if(!mobile()){orb.style.top=Math.round(cur-18)+"px";card.style.top=Math.round(Math.max(12,Math.min(window.innerHeight-card.offsetHeight-12,cur-30)))+"px"}
    requestAnimationFrame(tick);
  }
  window.addEventListener("resize",function(){layout();onScroll()});
  window.addEventListener("scroll",onScroll,{passive:true});
  setInterval(function(){if(lock&&Date.now()>lock){lock=0;onScroll()}},400);
  window.addEventListener("load",function(){layout();onScroll()});
  layout();onScroll();cur=target;tick();
  setTimeout(function(){if(!started&&!open)intro()},900);
})();
