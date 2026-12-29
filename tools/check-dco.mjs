import { execFileSync } from "node:child_process";

const baselineRef = "refs/remotes/origin/policy/dco-baseline-v1";
const head = process.env.DCO_HEAD_SHA;
if (!head) throw new Error("DCO_HEAD_SHA is required.");

try {
  execFileSync("git", ["fetch", "origin", "refs/heads/policy/dco-baseline-v1:" + baselineRef], { stdio: "inherit" });
} catch {
  console.error("DCO baseline branch is missing. Maintainers must publish policy/dco-baseline-v1 before enforcement can run.");
  process.exit(2);
}

try {
  execFileSync("git", ["merge-base", "--is-ancestor", baselineRef, head], { stdio: "ignore" });
} catch {
  console.error("This contribution branch does not include the DCO enforcement baseline. Update it from the current target branch before requesting review.");
  process.exit(2);
}

const range = `${baselineRef}..${head}`;
const raw = execFileSync("git", ["log", "--reverse", "--format=%H%x1f%an%x1f%ae%x1f%B%x1e", range], { encoding: "utf8" });
const records = raw.split("\x1e").map((item) => item.trim()).filter(Boolean);
const failures = [];

for (const record of records) {
  const [sha, authorName, authorEmail, ...messageParts] = record.split("\x1f");
  const message = messageParts.join("\x1f");
  const trailers = [...message.matchAll(/^Signed-off-by:\\s*(.*?)\\s*<([^<>]+)>\\s*$/gim)];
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
