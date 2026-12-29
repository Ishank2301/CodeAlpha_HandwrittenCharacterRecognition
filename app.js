const el = id => document.getElementById(id);
const result = el("result");
const buttons = document.querySelectorAll("button");
buttons.forEach(b => b.disabled = true);
const model = await fetch("./model.json").then(r => {
  if (!r.ok) throw Error("Model unavailable");
  return r.json();
}).catch(() => {
  result.textContent = "Could not load the model. Check your connection and reload.";
});
if (model) {
  buttons.forEach(b => b.disabled = false);
  result.textContent = "";
  setup(model);
}

function setup(model) {
  const pad = el("pad"), ctx = pad.getContext("2d", {willReadFrequently:true});
  const clear = () => { ctx.clearRect(0,0,256,256); result.textContent = ""; };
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
    result.textContent = "";
  };
  pad.onpointermove = e => {
    if (pad.hasPointerCapture(e.pointerId)) { ctx.lineTo(...point(e)); ctx.stroke(); }
  };
  el("clear").onclick = clear;
  el("sample").onclick = () => {
    clear();
    model.sample.forEach((v,i) => {
      ctx.fillStyle = "rgba(255,255,255," + v + ")";
      ctx.fillRect(i%8*32,Math.floor(i/8)*32,32,32);
    });
    el("run").click();
  };
  el("run").onclick = () => {
    const pixels = ctx.getImageData(0,0,256,256).data;
    const features = new Float64Array(64);
    for (let i=0; i<65536; i++) {
      features[Math.floor(i/8192)*8 + Math.floor(i%256/32)] += pixels[4*i+3]/(255*1024);
    }
    if (!features.some(v => v > .05)) { result.textContent = "Draw a digit first."; return; }
    const scores = model.weights.map((row,j) => row.reduce((s,v,i) => s+v*features[i],model.bias[j]));
    const top = Math.max(...scores);
    const probability = 1 / scores.reduce((s,x) => s+Math.exp(x-top),0);
    result.textContent = "Prediction " + scores.indexOf(top) + " · model score " + Math.round(probability*100) + "%";
  };
}
