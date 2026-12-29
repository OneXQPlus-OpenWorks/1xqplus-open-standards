import { execFileSync } from "node:child_process";

const head = process.env.DCO_HEAD_SHA;
const base = process.env.DCO_BASE_SHA;
if (!head || !base) throw new Error("DCO_HEAD_SHA and DCO_BASE_SHA are required.");

const baseline = execFileSync("git", [
  "log", "--reverse", "--format=%H", "--diff-filter=A", "--", "DCO-ENFORCEMENT-BASELINE"
], { encoding: "utf8" }).trim().split("\n")[0];

if (!baseline) {
  console.error("DCO baseline marker is missing from the pull request head.");
  process.exit(2);
}

try {
  execFileSync("git", ["merge-base", "--is-ancestor", baseline, base], { stdio: "ignore" });
} catch {
  console.log("DCO bootstrap contribution: the target branch does not yet contain the published baseline. Enforcement starts on contributions targeting a branch that includes this baseline.");
  process.exit(0);
}

try {
  execFileSync("git", ["merge-base", "--is-ancestor", baseline, head], { stdio: "ignore" });
} catch {
  console.error("This contribution branch does not include the DCO enforcement baseline. Update it from the current target branch before requesting review.");
  process.exit(2);
}

const range = `${baseline}..${head}`;
const raw = execFileSync("git", ["log", "--no-merges", "--reverse", "--format=%H%x1f%an%x1f%ae%x1f%B%x1e", range], { encoding: "utf8" });
const records = raw.split("\x1e").map((item) => item.trim()).filter(Boolean);
const failures = [];

for (const record of records) {
  const [sha, authorName, authorEmail, ...messageParts] = record.split("\x1f");
  const message = messageParts.join("\x1f");
  const trailers = [...message.matchAll(/^Signed-off-by:\s*(.*?)\s*<([^<>]+)>\s*$/gim)];
  const matching = trailers.some((match) =>
    match[1].trim().toLowerCase() === authorName.trim().toLowerCase() &&
    match[2].trim().toLowerCase() === authorEmail.trim().toLowerCase()
  );
  if (!matching) failures.push({ sha, authorName, authorEmail });
}

if (failures.length) {
  console.error("DCO check failed. Each new commit must contain a Signed-off-by trailer matching its commit author.");
  for (const item of failures) console.error(`${item.sha.slice(0, 12)} — ${item.authorName} <${item.authorEmail}>`);
  console.error("Create commits with: git commit -s");
  process.exit(1);
}

console.log(`DCO check passed: ${records.length} new commit(s) checked after the published baseline.`);
