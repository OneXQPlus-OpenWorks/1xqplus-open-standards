import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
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

function fixture() {
  const cwd = mkdtempSync(join(tmpdir(), "openworks-dco-"));
  git(cwd, ["init", "-b", "main"]);
  git(cwd, ["config", "user.name", authorName]);
  git(cwd, ["config", "user.email", authorEmail]);
  writeFileSync(join(cwd, "base.txt"), "base\n");
  git(cwd, ["add", "base.txt"]);
  git(cwd, ["commit", "-m", "base"]);
  const preBaseline = git(cwd, ["rev-parse", "HEAD"]);
  writeFileSync(join(cwd, "DCO-ENFORCEMENT-BASELINE"), "baseline\n");
  git(cwd, ["add", "DCO-ENFORCEMENT-BASELINE"]);
  git(cwd, ["commit", "-m", "governance: establish baseline"]);
  const baseline = git(cwd, ["rev-parse", "HEAD"]);
  return { cwd, preBaseline, baseline };
}

function commit(cwd, message, filename = "change.txt") {
  writeFileSync(join(cwd, filename), "test\n");
  git(cwd, ["add", filename]);
  git(cwd, ["commit", "-m", message]);
  return git(cwd, ["rev-parse", "HEAD"]);
}

function runChecker(cwd, baseSha) {
  const head = git(cwd, ["rev-parse", "HEAD"]);
  return spawnSync(process.execPath, [checker], {
    cwd,
    encoding: "utf8",
    env: { ...process.env, DCO_HEAD_SHA: head, DCO_BASE_SHA: baseSha }
  });
}

test("skips bootstrap PR while its target branch does not yet contain the baseline", (t) => {
  const { cwd, preBaseline } = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  const result = runChecker(cwd, preBaseline);
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /DCO bootstrap contribution/);
});

test("accepts a branch with only the grandfathered baseline after activation", (t) => {
  const { cwd, baseline } = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  const result = runChecker(cwd, baseline);
  assert.equal(result.status, 0, result.stderr);
});

test("accepts a new commit with a matching author sign-off", (t) => {
  const { cwd, baseline } = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: signed contribution\n\nSigned-off-by: OpenWorks Test Author <dco-test@example.invalid>");
  const result = runChecker(cwd, baseline);
  assert.equal(result.status, 0, result.stderr);
});

test("rejects a new commit without a sign-off", (t) => {
  const { cwd, baseline } = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: unsigned contribution");
  const result = runChecker(cwd, baseline);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /DCO check failed/);
});

test("rejects a sign-off that does not match the commit author", (t) => {
  const { cwd, baseline } = fixture();
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  commit(cwd, "feat: mismatched contribution\n\nSigned-off-by: Different Person <different@example.invalid>");
  const result = runChecker(cwd, baseline);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /DCO check failed/);
});
