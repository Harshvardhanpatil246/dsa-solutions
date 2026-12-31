// Cuts one lesson file into questions, adding any function or constant a question borrows.
function parseLesson(text) {
  const lines = text.replace(/\r/g, "").split("\n");
  const defs = {}, blocks = [];
  let block = null;
  lines.forEach((line, i) => {
    const def = line.match(/^(?:def (\w+)|([A-Z]{2,}) =)/);
    if (def && def[1] !== "check") {
      let end = i + 1;
      while (end < lines.length && /^\s+\S/.test(lines[end])) end++;
      defs[def[1] || def[2]] = lines.slice(i, end).join("\n");
    }
    const q = line.match(/^# (\d+)(?: and (\d+))?\. (.+)/);
    if (q) blocks.push(block = { no: +q[1], label: q[2] ? q[1] + ", " + q[2] : q[1], title: q[3], lines: [] });
    else if (line.startsWith("print(\"All checks")) block = null;
    else if (block) block.lines.push(line);
  });
  for (const b of blocks) {
    let code = b.lines.join("\n").trim();
    const uses = [], seen = new Set();
    const add = src => {
      for (const name in defs) {
        if (seen.has(name) || code.includes(defs[name]) || !new RegExp("\\b" + name + "\\b").test(src)) continue;
        seen.add(name);
        add(defs[name]);
        uses.push(defs[name]);
      }
    };
    add(code);
    b.code = (uses.length ? "# used by this solution\n" + uses.join("\n") + "\n\n# solution\n" : "") + code;
  }
  return blocks;
}
if (typeof module !== "undefined") module.exports = parseLesson;
