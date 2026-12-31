// Rebuilds sebi.js from inputs.txt (number|sample input|code) and runs every program. Run: node build-sebi.js
const fs = require("fs"), path = require("path"), { spawnSync } = require("child_process");
const spec = "inputs.txt";
process.chdir(__dirname);
const parse = require(path.resolve("parse.js"));
const [MODULES] = new Function(fs.readFileSync("content.js", "utf8") + ";return [MODULES]")();
const all = {};
for (const [, ls] of MODULES) for (const [, f] of ls) for (const q of parse(fs.readFileSync(f, "utf8"))) all[q.no] = q;
const R = { N: "int(input())", I: "map(int, input().split())", L: "list(map(int, input().split()))", S: "input()", W: "input().split()",
  M: "[list(map(int, input().split())) for _ in range(int(input()))]" };
const out = {}, bad = [];
for (const line of fs.readFileSync(spec, "utf8").replace(/\r/g, "").trim().split("\n")) {
  const [no, stdin, ...rest] = line.split("|");
  let main = rest.join("|").split(";").join("\n").replace(/\{P\}\((.*)\)$/m, 'print("\\n".join($1))').replace(/\(\{I\}\)/g, "(*" + R.I + ")").replace(/\{([NILSWM])\}/g, (_, k) => R[k]);
  const code = all[no].code.split("\nimport datetime")[0].replace(/^check\(.*(\n[ \t]+.*)*/gm, "").trimEnd();
  const program = code + "\n\n# read input, then print the answer\n" + main + "\n";
  const input = stdin.split(";").join("\n") + "\n";
  const r = spawnSync("python", ["-I", "-c", program], { input, encoding: "utf8" });
  if (r.status) bad.push(no + ": " + r.stderr.trim().split("\n").pop());
  out[no] = [input.trimEnd(), r.stdout.replace(/\r/g, "").trimEnd(), program];
}
const missing = Object.keys(all).filter(no => !out[no]);
fs.writeFileSync("sebi.js", "// Coding test practice: [sample input, output, program] for each question number.\nconst SEBI = " + JSON.stringify(out, null, 0) + ";\n");
console.log("programs", Object.keys(out).length, "missing", missing, "failed", bad);
