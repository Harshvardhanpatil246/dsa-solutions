const $ = id => document.getElementById(id);
const list = [], modules = [], MINE = {};
let at = -1;

const store = (key, value) => {
  try { if (value === undefined) return localStorage.getItem(key); localStorage.setItem(key, value); } catch (e) {}
};
const done = new Set(JSON.parse(store("done") || "[]"));
document.documentElement.classList.toggle("dark", (store("theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")) === "dark");

function color(code) {
  const safe = code.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const re = /(#.*)|("""[\s\S]*?"""|f?"(?:\\.|[^"\\\n])*"|f?'(?:\\.|[^'\\\n])*')|\b(def|return|if|elif|else|for|while|in|not|and|or|is|import|global|assert|True|False|None)\b|\b(\d+(?:\.\d+)?)\b/g;
  return safe.replace(re, (m, c, s, k) => `<span class="${c ? "c" : s ? "s" : k ? "k" : "n"}">${m}</span>`);
}

// First section: a short list of the most likely questions, with fuller hints.
async function shortList() {
  const res = await fetch("short-list/short-list.py");
  if (!res.ok) return;
  const mod = { name: "Short list (must do)", items: [] };
  modules.push(mod);
  $("nav").insertAdjacentHTML("beforeend", `<h3>${mod.name}</h3>`);
  const parts = (await res.text()).replace(/\r/g, "").split(/^# -{5,} (.+?) -{5,}$/m);
  for (let i = 1; i < parts.length; i += 2) {
    const box = document.createElement("details");
    box.innerHTML = `<summary>${parts[i]}</summary>`;
    $("nav").append(box);
    for (const q of parseLesson(parts[i + 1])) {
      const lines = q.code.split("\n");
      const a = document.createElement("a");
      a.href = "#k" + q.no;
      a.textContent = q.label + ". " + q.title;
      box.append(a);
      const item = { ...q, no: 1000 + q.no, short: true, a, box, where: "Short list / " + parts[i],
        hint: lines.filter(l => l.startsWith("#> ")).map(l => l.slice(3)).join(" "),
        code: lines.filter(l => !l.startsWith("#> ") && !l.startsWith("assert ")).join("\n").trim() };
      list.push(item);
      mod.items.push(item);
    }
  }
}

async function load() {
  await shortList();
  for (const [name, lessons] of MODULES) {
    const mod = { name, items: [] };
    modules.push(mod);
    $("nav").insertAdjacentHTML("beforeend", `<h3>${name}</h3>` + (lessons.length ? "" : "<small>Coming soon</small>"));
    for (const [lesson, file] of lessons) {
      const box = document.createElement("details");
      box.innerHTML = `<summary>${lesson}</summary>`;
      $("nav").append(box);
      const res = await fetch(file);
      if (!res.ok) throw new Error(file);
      for (const q of parseLesson(await res.text())) {
        const a = document.createElement("a");
        a.href = "#q" + q.no;
        a.textContent = q.label + ". " + q.title;
        box.append(a);
        const item = { ...q, where: name + " / " + lesson, a, box };
        list.push(item);
        mod.items.push(item);
      }
    }
  }
  practice();
  try {
    const res = await fetch("my-solutions/solutions.py");
    if (res.ok) (await res.text()).replace(/\r/g, "").split(/^# (?=\d+\.)/m).slice(1).forEach(b => { MINE[parseInt(b)] = b.slice(b.indexOf("\n") + 1).trim(); });
  } catch (e) {}
  show();
}

// Separate section: the same questions as programs that read input.
function practice() {
  $("nav").insertAdjacentHTML("beforeend", "<h3>Coding test practice (with input)</h3>");
  const boxes = new Map();
  for (const q of list.filter(q => SEBI[q.no])) {
    const [module, lesson] = q.where.split(" / ");
    if (!boxes.has(module)) {
      const box = document.createElement("details");
      box.innerHTML = `<summary>${module.replace(/^Module \d+: /, "")}</summary>`;
      $("nav").append(box);
      boxes.set(module, box);
    }
    const [input, output, code] = SEBI[q.no];
    const a = document.createElement("a");
    a.href = "#s" + q.no;
    a.textContent = q.a.textContent;
    boxes.get(module).append(a);
    list.push({ ...q, a, box: boxes.get(module), code, input, output, test: true, where: "Coding test practice / " + lesson });
  }
}

const hash = q => q.short ? "k" + (q.no - 1000) : (q.test ? "s" : "q") + q.no;

function progress() {
  const count = items => items.filter(q => done.has(q.no)).length;
  const main = list.filter(q => !q.test && !q.short);
  $("progress").textContent = `${count(main)} / ${main.length} done`;
  list.forEach(q => q.a.classList.toggle("ok", done.has(q.no)));
  $("cards").innerHTML = modules.map(({ name, items }) => items.length
    ? `<a class="card" href="#${hash(items.find(q => !done.has(q.no)) || items[0])}"><h2>${name}</h2><p>${count(items)} of ${items.length} done</p><progress value="${count(items)}" max="${items.length}"></progress></a>`
    : `<div class="card"><h2>${name}</h2><p>Coming soon</p></div>`).join("");
}

function show() {
  at = list.findIndex(q => "#" + hash(q) === location.hash);
  const q = list[at];
  $("home").hidden = !!q;
  $("page").hidden = !q;
  document.body.classList.remove("open");
  list.forEach(x => x.a.classList.toggle("on", x === q));
  progress();
  scrollTo(0, 0);
  if (!q) return;
  const same = list.filter(x => x.test === q.test && !x.short === !q.short);
  $("where").textContent = `${q.where} (${same.indexOf(q) + 1} of ${same.length})`;
  $("io").hidden = !q.test;
  $("mine").hidden = q.test || !MINE[q.no];
  $("mycode").innerHTML = color(MINE[q.no] || "");
  $("in").textContent = q.input || "";
  $("out").textContent = q.output || "";
  $("other").href = (q.test ? "#q" : "#s") + q.no;
  $("other").textContent = q.test ? "See the solution only" : "Practise with input";
  $("title").textContent = q.label + ". " + q.title;
  $("note").hidden = !!q.short;
  $("switch").hidden = !!q.short;
  $("note").textContent = "Idea: " + (NOTES[q.no] || "");
  $("ask").textContent = q.hint || HINTS[q.no] || "";
  const s = SEBI[q.no];
  $("ex").hidden = !s;
  $("ex").textContent = s ? "Example input:\n" + s[0] + "\nOutput:\n" + s[1] : "";
  $("code").innerHTML = color(q.code);
  $("done").checked = done.has(q.no);
  $("copy").textContent = "Copy";
  $("prev").disabled = at === 0;
  $("next").disabled = at === list.length - 1;
  q.box.open = true;
  q.a.scrollIntoView({ block: "nearest" });
}

const go = step => { if (list[at + step]) location.hash = hash(list[at + step]); };
$("prev").onclick = () => go(-1);
$("next").onclick = () => go(1);
$("menu").onclick = () => document.body.classList.toggle("open");
$("theme").onclick = () => store("theme", document.documentElement.classList.toggle("dark") ? "dark" : "light");
$("copy").onclick = () => navigator.clipboard.writeText(list[at].code).then(() => $("copy").textContent = "Copied");
$("done").onchange = e => {
  done[e.target.checked ? "add" : "delete"](list[at].no);
  store("done", JSON.stringify([...done]));
  progress();
};
$("search").oninput = e => {
  const text = e.target.value.trim().toLowerCase();
  list.forEach(q => q.a.hidden = !q.a.textContent.toLowerCase().includes(text));
  new Set(list.map(q => q.box)).forEach(box => {
    const items = list.filter(q => q.box === box);
    box.hidden = items.every(q => q.a.hidden);
    box.open = text ? !box.hidden : items.includes(list[at]);
  });
};
addEventListener("hashchange", show);
addEventListener("keydown", e => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.target.type === "search" || at < 0) return;
  if (e.key === "ArrowLeft") go(-1);
  if (e.key === "ArrowRight") go(1);
});
load().catch(e => $("cards").textContent = "Could not load: " + e.message);
