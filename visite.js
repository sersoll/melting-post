;(function(){try{
var N='sersoll-melting-post',B='https://abacus.jasoncameron.dev/hit/'+N+'/',l=location;
if(l.hostname!='sersoll.github.io'||navigator.webdriver||/\/visite\//.test(l.pathname))return;
try{if(localStorage.getItem('mp-nonconto'))return}catch(e){}
var g=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Rome',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()),h='';
try{h=new URL(document.referrer).hostname}catch(e){}
function c(k){fetch(B+k,{mode:'cors',credentials:'omit',referrerPolicy:'no-referrer',keepalive:true}).catch(function(){})}
c('pagine-'+g);
if(h==l.hostname)return;
var u=((l.search.match(/[?&]utm_source=([a-z]+)/i)||[])[1]||'').toLowerCase(),C=['whatsapp','telegram','tiktok','youtube','instagram','facebook','email','google'],s=C.indexOf(u)>=0?u:'';
if(!s)s=!h?'diretto':/(^|\.)google\./.test(h)?'google':/(^|\.)(youtube\.com|youtu\.be)$/.test(h)?'youtube':/(^|\.)t\.me$|telegram/.test(h)?'telegram':/mail\./.test(h)?'email':C.filter(function(x){return h.indexOf(x+'.')>=0})[0]||'altri';
c('visite-'+g);c('da-'+s);c('da-'+s+'-'+g);
}catch(e){}})();