/* ---------- button sound effects (respect the ringer switch on iPhone) ---------- */
let sfxCtx=null,tapT=0,sfxBusy=()=>false;
function sfxOn(){return S.set.sfx!==false}
function sessionType(t){try{if(navigator.audioSession&&navigator.audioSession.type!==t)navigator.audioSession.type=t}catch(e){}}
function sfx(name){
  if(name!=='tap')clearTimeout(tapT);
  if(!sfxOn())return;
  try{
    if(!sfxBusy())sessionType('ambient');            // ambient = silent when the ringer is off
    sfxCtx=sfxCtx||new (window.AudioContext||window.webkitAudioContext)();
    if(sfxCtx.state==='suspended')sfxCtx.resume();
    const t=sfxCtx.currentTime+.005,out=sfxCtx.createGain();out.gain.value=.55;out.connect(sfxCtx.destination);
    const note=(f,d,len,vol,type='sine',bend=0)=>{const o=sfxCtx.createOscillator(),g=sfxCtx.createGain();o.type=type;o.frequency.setValueAtTime(f,t+d);if(bend)o.frequency.exponentialRampToValueAtTime(f*bend,t+d+len);
      g.gain.setValueAtTime(0,t+d);g.gain.linearRampToValueAtTime(vol,t+d+.008);g.gain.exponentialRampToValueAtTime(.0008,t+d+len);o.connect(g).connect(out);o.start(t+d);o.stop(t+d+len+.02)};
    const noise=(d,len,vol,freq)=>{const n=Math.floor(sfxCtx.sampleRate*len),b=sfxCtx.createBuffer(1,n,sfxCtx.sampleRate),c=b.getChannelData(0);for(let i=0;i<n;i++)c[i]=(Math.random()*2-1)*(1-i/n);
      const s=sfxCtx.createBufferSource(),f=sfxCtx.createBiquadFilter(),g=sfxCtx.createGain();s.buffer=b;f.type='bandpass';f.frequency.value=freq;f.Q.value=.8;g.gain.value=vol;s.connect(f).connect(g).connect(out);s.start(t+d)};
    ({
      tap:()=>note(1800,0,.035,.06,'triangle'),
      flip:()=>{note(587.3,0,.16,.11,'sine',1.06);note(880,.05,.2,.07,'sine')},
      again:()=>{note(392,0,.12,.16,'triangle');note(294,.09,.18,.14,'triangle')},
      hard:()=>note(523.3,0,.14,.13,'triangle'),
      good:()=>{note(659.3,0,.1,.13,'triangle');note(880,.07,.16,.13,'triangle')},
      easy:()=>{note(784,0,.09,.11,'triangle');note(1046.5,.06,.1,.11,'triangle');note(1568,.12,.2,.08,'sine')},
      know:()=>{note(1318.5,0,.18,.1,'sine');note(1975.5,.08,.3,.08,'sine')},
      right:()=>{note(880,0,.09,.12,'triangle');note(1318.5,.07,.22,.12,'triangle')},
      wrong:()=>{note(220,0,.16,.14,'square',.85);note(207.7,.1,.2,.1,'square',.85)},
      add:()=>{note(1046.5,0,.08,.1,'triangle');note(1396.9,.05,.14,.1,'triangle')},
      done:()=>[523.3,659.3,784,1046.5].forEach((f,i)=>note(f,i*.08,.3,.1,'triangle')),
      rec:()=>note(987.8,0,.08,.1,'sine'),
    })[name]();
  }catch(e){}
}
// a soft tick for any other button; specific sounds cancel it
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button,a,[role=button]');if(b&&!b.hasAttribute('data-nosfx')){clearTimeout(tapT);tapT=setTimeout(()=>sfx('tap'),0)}},true);
