const $ = id => document.getElementById(id);
const list = [];
let at = 0;

async function load() {
  const nav = $("nav");
  nav.textContent = "";
  for (const [module, lessons] of MODULES) {
    nav.insertAdjacentHTML("beforeend", "<h3>" + module + "</h3>");
    if (!lessons.length) nav.insertAdjacentHTML("beforeend", "<p>Coming soon</p>");
    for (const [lesson, file] of lessons) {
      const box = document.createElement("details");
      box.innerHTML = "<summary>" + lesson + "</summary>";
      nav.append(box);
      const res = await fetch(file);
      if (!res.ok) throw new Error(file);
      for (const q of parseLesson(await res.text())) {
        const a = document.createElement("a");
        a.href = "#q" + q.no;
        a.textContent = q.label + ". " + q.title;
        box.append(a);
        list.push({ ...q, where: module + " / " + lesson, a, box });
      }
    }
  }
  show();
}

function show() {
  at = Math.max(0, list.findIndex(q => "#q" + q.no === location.hash));
  const q = list[at];
  $("where").textContent = q.where + " (" + (at + 1) + " of " + list.length + ")";
  $("title").textContent = q.label + ". " + q.title;
  $("note").textContent = NOTES[q.no] || "";
  $("code").textContent = q.code;
  list.forEach(x => x.a.classList.toggle("on", x === q));
  q.box.open = true;
  $("prev").disabled = at === 0;
  $("next").disabled = at === list.length - 1;
  scrollTo(0, 0);
}

const go = step => { if (list[at + step]) location.hash = "q" + list[at + step].no; };
$("prev").onclick = () => go(-1);
$("next").onclick = () => go(1);
addEventListener("hashchange", () => list.length && show());
addEventListener("keydown", e => {
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key === "ArrowLeft") go(-1);
  if (e.key === "ArrowRight") go(1);
});
load().catch(e => { $("title").textContent = "Could not load: " + e.message; });
