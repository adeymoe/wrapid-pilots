
(function(){
  var C=JSON.parse(document.getElementById("cfg").textContent);C.demos=C.demos||[];
  var $=function(id){return document.getElementById(id)};
  var usd=function(n){return "$"+Math.round(n).toLocaleString("en-US")};
  var DAYS=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
  function isOpen(h,day,hr){var w=(h&&h[day])||[];for(var i=0;i<w.length;i++){if(hr>=w[i][0]&&hr<w[i][1])return true}return false}

  /* Week chart */
  var grid=$("weekGrid");
  if(grid&&C.hours){DAYS.forEach(function(d){
    var lab=document.createElement("span");lab.className="day";lab.textContent=d;grid.appendChild(lab);
    var row=document.createElement("div");row.className="hours";
    for(var h=0;h<24;h++){var c=document.createElement("i");c.className="h"+(isOpen(C.hours,d,h+0.5)?" open":"");row.appendChild(c)}
    grid.appendChild(row);
  })}

  /* Chat */
  if(C.chat&&$("msgs")){
    var ch=C.chat,msgs=$("msgs"),chips=$("chips"),inp=$("chatIn");
    var add=function(t,who,x){var m=document.createElement("div");m.className="msg "+who+(x?" "+x:"");m.textContent=t;msgs.appendChild(m);msgs.scrollTop=msgs.scrollHeight};
    var setChips=function(l){chips.innerHTML="";l.forEach(function(t){var b=document.createElement("button");b.type="button";b.className="chip";b.textContent=t;b.onclick=function(){ask(t)};chips.appendChild(b)})};
    var med=ch.medical?new RegExp(ch.medical,"i"):null;
    var reply=function(q){
      var t=q.toLowerCase();
      if(med&&med.test(t)){add(ch.handoff,"bot","handoff");setChips(ch.chips_after||ch.chips);return}
      if(/(book|appointment|consult|schedule)/.test(t)&&$("booking")){add(ch.book_reply,"bot");setTimeout(function(){$("booking").scrollIntoView({behavior:"smooth"})},700);setChips(ch.chips_after||ch.chips);return}
      for(var i=0;i<ch.faqs.length;i++){var f=ch.faqs[i];for(var j=0;j<f.k.length;j++){if(t.indexOf(f.k[j])>-1){add(f.a,"bot");setChips(f.chips||ch.chips_after||ch.chips);return}}}
      add(ch.fallback,"bot");setChips(ch.chips);
    };
    var ask=function(q){if(!q.trim())return;add(q,"me");inp.value="";setTimeout(function(){reply(q)},550)};
    $("composer").addEventListener("submit",function(ev){ev.preventDefault();ask(inp.value)});
    add(ch.greeting,"bot");setChips(ch.chips);
  }

  /* Booking */
  var daysEl=$("days");
  if(daysEl){
    var slotsEl=$("slots"),bookBtn=$("bookBtn"),chosenDay=null,chosenSlot=null,dates=[];
    var SH=C.slot_hours||{Mon:[[10,18]],Tue:[[10,18]],Wed:[[10,18]],Thu:[[10,18]],Fri:[[10,18]],Sat:[[10,16]]};
    var wd=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],mo=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    var d=new Date();d.setDate(d.getDate()+1);var guard=0;
    while(dates.length<5&&guard<30){var k=wd[d.getDay()];if(SH[k]&&SH[k].length)dates.push(new Date(d));d.setDate(d.getDate()+1);guard++}
    var check=function(){bookBtn.disabled=!(chosenDay!==null&&chosenSlot)};
    var renderSlots=function(){
      slotsEl.innerHTML="";var w=SH[wd[dates[chosenDay].getDay()]]||[],n=0;
      w.forEach(function(win){for(var t=win[0];t<=win[1]-0.5;t+=0.5){n++;
        var h=Math.floor(t),m=t%1?"30":"00",lbl=(h>12?h-12:h)+":"+m+(h<12?" am":" pm");
        var b=document.createElement("button");b.type="button";b.className="slot";b.textContent=lbl;b.setAttribute("aria-pressed","false");
        if((n*7+chosenDay*3)%5===0)b.disabled=true;
        (function(btn,l){btn.onclick=function(){[].forEach.call(slotsEl.children,function(x){x.setAttribute("aria-pressed","false")});btn.setAttribute("aria-pressed","true");chosenSlot=l;check()}})(b,lbl);
        slotsEl.appendChild(b)}});
    };
    dates.forEach(function(dt,i){
      var b=document.createElement("button");b.type="button";b.className="dbtn";b.setAttribute("aria-pressed","false");
      var s1=document.createElement("span");s1.textContent=wd[dt.getDay()];var bb=document.createElement("b");bb.textContent=dt.getDate();b.appendChild(s1);b.appendChild(bb);
      b.onclick=function(){[].forEach.call(daysEl.children,function(x){x.setAttribute("aria-pressed","false")});b.setAttribute("aria-pressed","true");chosenDay=i;chosenSlot=null;renderSlots();check()};
      daysEl.appendChild(b);
    });
    if(daysEl.children.length)daysEl.children[0].click();
    bookBtn.onclick=function(){
      var dt=dates[chosenDay],name=$("bName").value.trim(),loc=$("bLoc")?" at "+$("bLoc").value:"";
      $("confirmText").textContent=(name?name+", your ":"Your ")+$("proc").value.toLowerCase()+" appointment is booked"+loc+" for "+wd[dt.getDay()]+" "+dt.getDate()+" "+mo[dt.getMonth()]+" at "+chosenSlot+".";
      $("bookForm").style.display="none";$("confirm").style.display="block";
    };
    $("resetBook").onclick=function(){$("bookForm").style.display="block";$("confirm").style.display="none";chosenDay=null;chosenSlot=null;slotsEl.innerHTML="";[].forEach.call(daysEl.children,function(x){x.setAttribute("aria-pressed","false")});check()};
  }

  /* Missed call replay */
  var sim=$("simCall");
  if(sim){sim.onclick=function(){
    var bs=["b1","b2","b3"].map($);bs.forEach(function(b){b.classList.remove("show")});sim.disabled=true;
    setTimeout(function(){bs[0].classList.add("show")},800);setTimeout(function(){bs[1].classList.add("show")},1700);setTimeout(function(){bs[2].classList.add("show");sim.disabled=false},3300);
  }}

  /* Calculator */
  var ids=["cCalls","cMiss","cForms","cLost","cConv","cVal","cWage"];
  function calc(){
    var g=function(id){return $(id)?+$(id).value:0};
    var calls=g("cCalls"),miss=g("cMiss")/100,forms=g("cForms"),lost=g("cLost")/100,conv=g("cConv")/100,val=g("cVal"),wage=g("cWage");
    $("oCalls").textContent=calls;$("oMiss").textContent=Math.round(miss*100)+"%";$("oForms").textContent=forms;$("oLost").textContent=Math.round(lost*100)+"%";$("oConv").textContent=Math.round(conv*100)+"%";$("oVal").textContent=usd(val);
    if($("oWage"))$("oWage").textContent=usd(wage);
    var wk=4.33,missedM=calls*miss*wk,lostM=(calls*miss+forms)*lost*wk,rev=lostM*conv*val,hours=(calls*miss+forms)*2*4/60*wk;
    $("rMissed").textContent=Math.round(missedM);$("rLostC").textContent=Math.round(lostM);$("rRev").textContent=usd(rev);$("rYear").textContent=usd(rev*12);
    if($("rHours"))$("rHours").textContent=Math.round(hours);
    if($("rStaff"))$("rStaff").textContent=usd(hours*wage);
    if($("hRev"))$("hRev").textContent=usd(rev);
    C.demos.forEach(function(dm,i){var el=$("d"+(i+1));if(!el||!dm.cost)return;
      var v=dm.cost==="forms"?forms*lost*wk*conv*val:dm.cost==="calls"?calls*miss*lost*wk*conv*val:rev;el.textContent=usd(v)});
  }
  ids.forEach(function(id){if($(id))$(id).addEventListener("input",calc)});
  if($("cCalls"))calc();

  /* Value rows */
  var vr=$("vRows");
  if(vr&&C.values){C.values.forEach(function(p){
    var row=document.createElement("div");row.className="vrow";
    var n=document.createElement("b");n.textContent=p[0];
    var bar=document.createElement("div");bar.className="vbar";bar.setAttribute("aria-hidden","true");
    var i=document.createElement("i");var lo=p[1],hi=p[2],mx=C.values_max;
    if(lo===hi){i.style.left="0";i.style.width=(hi/mx*100)+"%"}else{i.style.left=(lo/mx*100)+"%";i.style.width=((hi-lo)/mx*100)+"%"}
    bar.appendChild(i);
    var a=document.createElement("span");a.className="amt";a.textContent=lo===hi?usd(lo)+(p[3]?" "+p[3]:""):usd(lo)+" to "+usd(hi);
    row.appendChild(n);row.appendChild(bar);row.appendChild(a);vr.appendChild(row);
  })}
})();
