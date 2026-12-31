const el = id => document.getElementById(id)
const result = el('result')
result.textContent = ''
let current
async function predict(input, format) {
  current?.abort()
  const signal = (current = new AbortController()).signal
  const timeout = setTimeout(() => {
    if (!signal.aborted) {
      current.abort()
      result.textContent = 'Request timed out. Please retry.'
    }
  }, 15000)
  result.textContent = 'Classifying…'
  try {
    const res = await fetch('/api/predict', {method:'POST', headers:{'Content-Type':'application/json'},body:JSON.stringify(input),signal})
    if (signal.aborted) return
    if (res.status === 422) { result.textContent = 'Check the input and try again.'; return }
    if (!res.ok) throw Error()
    const payload = await res.json()
    if (!signal.aborted) result.textContent = format(payload)
  } catch {
    if (!signal.aborted) result.textContent = 'Classifier unavailable. Please try again.'
  } finally {
    clearTimeout(timeout)
  }
}
  const pad = el("pad"), ctx = pad.getContext("2d", {willReadFrequently:true});
  const clear = () => { ctx.clearRect(0,0,256,256); current?.abort(); result.textContent = ""; };
  ctx.lineCap = ctx.lineJoin = "round";
  ctx.lineWidth = 30;
  ctx.strokeStyle = "#ffffff";
  function point(e) {
    const r = pad.getBoundingClientRect();
    return [(e.clientX-r.left)*256/r.width,(e.clientY-r.top)*256/r.height];
  }
  pad.onpointerdown = e => {
    pad.setPointerCapture(e.pointerId);
    ctx.beginPath();
    ctx.moveTo(...point(e));
    current?.abort(); result.textContent = "";
  };
  pad.onpointermove = e => {
    if (pad.hasPointerCapture(e.pointerId)) {
      current?.abort();
      result.textContent = "";
      ctx.lineTo(...point(e));
      ctx.stroke();
    }
  };
  el("clear").onclick = clear;
  el("run").onclick = () => {
    const pixels = ctx.getImageData(0,0,256,256).data;
    const features = new Float64Array(64);
    for (let i=0; i<65536; i++) {
      features[Math.floor(i/8192)*8 + Math.floor(i%256/32)] += pixels[4*i+3]/(255*1024);
    }
    // Normalize each 32×32 cell to [0,1], the scale of load_digits / 16.
    if (!features.some(v => v > 0)) { result.textContent = "Draw a digit first."; return; }
    predict({features:Array.from(features)}, r => 'Prediction '+r.label+' · model score '+Math.round(100*r.score)+'%')
  }
