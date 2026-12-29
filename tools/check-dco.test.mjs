import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync, execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const checker = fileURLToPath(new URL("./check-dco.mjs", import.meta.url));
const authorName = "OpenWorks Test Author";
const authorEmail = "dco-test@example.invalid";

function git(cwd, args) {
  return execFileSync("git", args, { cwd, encoding: "utf8", stdio: "pipe" }).trim();
}

function fixture(withBaseline = true) {
  const cwd = mkdtempSync(join(tmpdir(), "openworks-dco-"));
  git(cwd, ["init", "-b", "main"]);
  git(cwd, ["config", "user.name", authorName]);
  git(cwd, ["config", "user.email", authorEmail]);
  if (withBaseline) {
    writeFileSync(join(cwd, "DCO-ENFORCEMENT-BASELINE"), "baseline\n");
    git(cwd, ["add", "DCO-ENFORCEMENT-BASELINE"]);
    git(cwd, ["commit", "-m", "governance: establish baseline"]);
  }
  return cwd;
}

function commit(cwd, message, filename = "change.txt") {
  writeFileSync(join(cwd, filename), "test\n");
  git(cwd, ["add", filename]);
  git(cwd, ["commit", "-m", message]);
  return git(cwd, ["rev-parse", "HEAD"]);
}

function runChecker(cwd) {
  const head = git(cwd, ["rev-parse", "HEAD"]);
  return spawnSync(process.execPath, [checker], {
    cwd,
    encoding: "utf8",
    env: { ...process.env, DCO_HEAD_SHA: head }
  });
}

test("accepts a branch with only the grandfathered baseline", (t) => {
  const cwd = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  const result = runChecker(cwd);
  assert.equal(result.status, 0, result.stderr);
});

test("accepts a new commit with a matching author sign-off", (t) => {
  const cwd = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: signed contribution\n\nSigned-off-by: OpenWorks Test Author <dco-test@example.invalid>");
  const result = runChecker(cwd);
  assert.equal(result.status, 0, result.stderr);
});

test("rejects a new commit without a sign-off", (t) => {
  const cwd = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: unsigned contribution");
  const result = runChecker(cwd);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /DCO check failed/);
});

test("rejects a sign-off that does not match the commit author", (t) => {
  const cwd = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: mismatched contribution\n\nSigned-off-by: Different Person <different@example.invalid>");
  const result = runChecker(cwd);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /DCO check failed/);
});

test("fails closed when the baseline marker is missing", (t) => {
  const cwd = fixture(false);
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: no baseline");
  const result = runChecker(cwd);
  assert.equal(result.status, 2);
  assert.match(result.stderr, /baseline marker is missing/);
});
