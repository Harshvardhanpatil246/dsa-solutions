// Rebuilds README.md from content.js and the lesson files, and runs every lesson.
const fs = require("fs"), { execFileSync } = require("child_process");
const parse = require("./parse.js");
const [MODULES, NOTES, HINTS] = new Function(fs.readFileSync("content.js", "utf8") + fs.readFileSync("hints.js", "utf8") + ";return [MODULES, NOTES, HINTS]")();
const slug = s => s.toLowerCase().replace(/[^a-z0-9 -]/g, "").replace(/ /g, "-");
const out = ["# DSA Solutions in Python", "", "**[Open the interactive page](https://harshvardhanpatil246.github.io/dsa-solutions/)**",
  "", "Try each question yourself first, then open the solution.", "",
  "The page also has a **Coding test practice** section: the same questions as programs that read input.", "", "| Module | Lessons | Questions |", "|---|---|---|"];
const detail = [], seen = new Set();
for (const [name, lessons] of MODULES) {
  let total = 0;
  detail.push("", "## " + name, "", "| Lesson | Name | Questions |", "|---|---|---|");
  lessons.forEach(([lesson, file], i) => {
    execFileSync("python", ["-I", file]);
    const lines = fs.readFileSync(file, "utf8").split("\n");
    const links = parse(lines.join("\n")).map(q => {
      if (seen.has(q.no) || !NOTES[q.no] || !HINTS[q.no]) throw new Error("bad number or missing note: " + q.no);
      seen.add(q.no);
      total += q.label.split(",").length;
      const line = lines.findIndex(l => l.startsWith(`# ${q.no}.`) || l.startsWith(`# ${q.no} and`)) + 1;
      return `[${q.label}. ${q.title}](${file}#L${line})`;
    });
    detail.push(`| ${i + 1} | [${lesson}](${file}) | ${links.join("<br>")} |`);
  });
  out.push(`| [${name}](#${slug(name)}) | ${lessons.length} | ${total} |`);
}
execFileSync("python", ["-I", "short-list/short-list.py"]);
const short = fs.readFileSync("short-list/short-list.py", "utf8").split("\n");
const links = short.map((l, i) => [l.match(/^# (\d+)\. (.+)/), i + 1]).filter(x => x[0]).map(([m, i]) => `[${m[1]}. ${m[2]}](short-list/short-list.py#L${i})`);
out.splice(out.findIndex(l => l.startsWith("|---")) + 1, 0, `| [Short list (must do)](#short-list-must-do) | 1 | ${links.length} |`);
detail.unshift("", "## Short list (must do)", "", "The questions most likely to be asked, with fuller hints.", "", links.join("<br>"));
fs.writeFileSync("README.md", out.concat(detail).join("\n") + "\n");
console.log("entries", seen.size, "- all lessons passed");
