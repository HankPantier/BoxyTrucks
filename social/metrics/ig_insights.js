// Run on an Instagram post page (instagram.com/p/<code>/). Clicks "View insights" and returns the numbers.
// Dec 14, 2026: Instagram now opens insights as a page (/insights/media/<media id>/) whose numbers load late,
// and its text reads "Views\nViews\n143", so this polls until "Follows" has loaded and matches without a leading newline.
// Faster: navigate straight to /insights/media/<media id>/ (the id is the shortcode's first 11 characters read as base-64,
// alphabet A-Z a-z 0-9 - _) and run only the part after the click.
await new Promise(r=>setTimeout(r,3000));
let b;
for(let i=0;i<10&&!b;i++){b=[...document.querySelectorAll('button,div[role=button],a')].find(x=>/^View insights$/.test((x.innerText||'').trim())); if(!b) await new Promise(r=>setTimeout(r,700));}
if(!b){ 'NOBUTTON '+location.pathname } else {
  b.click();
  let t='';
  for(let i=0;i<25;i++){await new Promise(r=>setTimeout(r,500)); t=(document.querySelector('[role=dialog]')||document.body).innerText; if(/Follows\n\d/.test(t)) break;}
  const g=(k)=>{const m=t.match(new RegExp(k+'\n([\\d,.]+%?)'));return m?m[1]:'';};
  JSON.stringify({p:location.pathname, views:g('Views'), viewers:g('Viewers'), likes:g('Likes'), comments:g('Comments'), saves:g('Saves'), shares:g('Shares'), visits:g('Profile visits'), taps:g('External link taps'), follows:g('Follows'), nonfollow:g('Non-followers')});
}
