"""Command line: python -m harness <check|fetch|build|run|proxy-check|judge|summarize|calibrate> [options]."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from . import arms, calibrate, controls, judge, proxycheck, retest, robustness, run, summarize
from .data import (
    BASELINE,
    ROOT,
    RUBRIC_SETS,
    DataError,
    executor_for,
    load_config,
    load_contestants,
    load_controls,
    private_tasks_dir,
)  # fmt: skip
from .data import load_tasks as _load_tasks

CACHE = ROOT / ".cache" / "repos"


def load_tasks(ids=None, rubric_set="main"):
    """Public tasks plus the held-out ones, when their private folder is configured."""
    return _load_tasks(ids=ids, private=private_tasks_dir(load_config()), rubric_set=rubric_set)


BUILD = ROOT / "build"


def _version_ok(minimum: str) -> tuple[bool, str]:
    try:
        out = subprocess.run(["claude", "--version"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return False, "claude not found"
    found = re.search(r"\d+\.\d+\.\d+", out)
    have = found.group(0) if found else "?"
    ok = found is not None and tuple(map(int, have.split("."))) >= tuple(map(int, minimum.split(".")))
    return ok, have


def _select(args, config):
    contestants = load_contestants()
    pilot = config.get("pilot") or {}
    arm_ids = args.arms or (pilot.get("arms") if args.pilot else None)
    task_ids = args.tasks or (pilot.get("tasks") if args.pilot else None)
    tasks = load_tasks(ids=task_ids)
    if arm_ids:
        known = {c.id: c for c in contestants}
        unknown = [a for a in arm_ids if a != BASELINE and a not in known]
        if unknown:
            raise DataError(f"unknown arm(s): {', '.join(unknown)}")
        chosen = [None if a == BASELINE else known[a] for a in arm_ids]
    else:
        chosen = [None, *contestants]
    return chosen, tasks


def cmd_check(args) -> int:
    config = load_config()
    contestants = load_contestants()
    tasks = load_tasks()
    executor, judge_model = config["executor"].get("model"), config["judge"]["model"]
    print(f"config: edition {config['edition']}, executor {executor}, judge {judge_model}")
    print(f"contestants: {len(contestants)} ({', '.join(c.id for c in contestants)})")
    print(f"tasks: {len(tasks)} ({', '.join(t.id for t in tasks)})")
    for c in contestants:
        missing = [t.id for t in tasks if not t.held_out and t.id not in c.coverage]  # held-out ids stay private
        if c.coverage and missing:
            raise DataError(f"contestants.yaml: {c.id} coverage lacks {', '.join(missing)}")
    if args.offline:  # CI: data only, no claude binary
        return 0
    minimum = config["executor"].get("min_claude_code", "0.0.0")
    ok, have = _version_ok(minimum)
    print(f"claude: {have} {'ok' if ok else f'(needs {minimum})'}")
    return 0 if ok else 1


def cmd_fetch(args) -> int:
    for c in load_contestants():
        if args.arms and c.id not in args.arms:
            continue
        path = arms.fetch(c, CACHE)
        print(f"{c.id}: {path} @ {c.commit[:12]}")
    return 0


def cmd_build(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    chosen, _ = _select(args, config)
    for c in chosen:
        repo = arms.fetch(c, CACHE) if c else None
        info = arms.build_arm(c, repo, BUILD / edition / (c.id if c else BASELINE))
        print(f"{info['arm']}: {len(info['plugins'])} plugin(s){' (proxy)' if info['proxy'] else ''} in {info['host']}")
    return 0


def cmd_run(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    if run.use_pinned_client(edition):
        print(f"using the edition's own Claude Code client: {run.pinned_client(edition)}", file=sys.stderr)
    ok, have = _version_ok(config["executor"].get("min_claude_code", "0.0.0"))
    if not ok:
        print(
            f"Claude Code {have} is too old or missing; need {config['executor']['min_claude_code']}+", file=sys.stderr
        )
        return 1
    chosen, tasks = _select(args, config)
    runs = (
        args.runs
        or ((config.get("pilot") or {}).get("runs_per_task") if args.pilot else None)
        or config["executor"]["runs_per_task"]
    )
    # The baseline first: every repo is compared with it.
    chosen.sort(key=lambda c: c is not None)
    incomplete = False
    if args.skills_only and args.forced:
        print("--skills-only and --forced are separate diagnostic arms: run one at a time", file=sys.stderr)
        return 2
    if args.skills_only or args.forced:  # the diagnostic arms: repos only, never the baseline
        chosen = [c for c in chosen if c is not None]
    if args.controls is not None:  # the pre-registered control arms (controls.yaml), never ranked
        if args.skills_only or args.forced or args.arms:
            print("--controls runs the control arms only: drop --arms, --skills-only and --forced", file=sys.stderr)
            return 2
        controls = load_controls()
        unknown = sorted(set(args.controls) - {c.id for c in controls})
        if unknown:
            raise DataError(f"unknown control(s): {', '.join(unknown)}")
        chosen = [c for c in controls if not args.controls or c.id in args.controls]
    for c in chosen:
        suffix = arms.SKILLS_ONLY if args.skills_only else arms.FORCED if args.forced else ""
        name = (c.id + suffix) if c else BASELINE
        print(f"== {name}", file=sys.stderr)
        executor = executor_for(c, config)
        if "Bash" in (executor.get("allow_tools") or []) and not run.sandbox_ready():
            print(f"{name}: Bash needs Claude Code's sandbox (bubblewrap and socat on Linux): not run", file=sys.stderr)
            incomplete = True
            continue
        report = run.run_arm(
            c,
            tasks,
            edition,
            executor,
            runs,
            cache=CACHE,
            build=BUILD,
            claude_version=have,
            reuse_from=args.baseline_from,
            skills_only=args.skills_only,
            forced=args.forced,
        )
        print(json.dumps({name: report}))
        if report.get("stopped"):
            return 3
        incomplete = incomplete or any(
            isinstance(v, dict) and (v.get("infra") or v.get("error")) for v in report.values()
        )
    if incomplete:
        print("Some runs are still missing (infrastructure errors): run the same command again.", file=sys.stderr)
        return 4
    return 0


def cmd_proxy_check(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    known = {c.id: c for c in load_contestants()}
    if args.arm not in known:
        raise DataError(f"unknown arm {args.arm}")
    c = known[args.arm]
    all_tasks = {t.id: t for t in load_tasks()}
    if args.task not in all_tasks:
        raise DataError(f"unknown task {args.task}")
    task = all_tasks[args.task]
    if task.held_out:  # its traces quote the private brief and would land in a public folder
        raise DataError(f"{task.id} is held out: proxy-check runs on public tasks only")
    repo_dir = arms.fetch(c, CACHE)
    runs_seen = judge.kept(edition, ROOT, all_tasks, config["executor"].get("model"), config["executor"])
    proxy = [m for _n, m, _a in runs_seen.get(c.id, {}).get(task.id, [])]
    builtin = {s for _n, m, _a in runs_seen.get(BASELINE, {}).get(task.id, []) for s in m.get("init_skills") or []}
    if not proxy:
        print(f"no runs of {c.id} on {task.id} in edition {edition}: run the arm first", file=sys.stderr)
    out = ROOT / "results" / edition / "proxy-check"
    bare = proxycheck.run_bare(c, repo_dir, task, config["executor"], runs=args.runs, out=out / f"{c.id}-{task.id}")
    names = [Path(rel).name or c.id for rel in c.skills]
    result = proxycheck.compare(bare, proxy, names, builtin)
    proxycheck.write_report(proxycheck.report_path(ROOT, edition, c.id, task), result)
    print(json.dumps(result, indent=2))
    return 0


def cmd_judge(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    run.use_pinned_client(edition)  # the Claude judge runs on the edition's client too
    result = judge.judge_edition(
        edition, load_tasks(rubric_set=args.rubric), config, model=args.model, dry_run=args.dry_run,
        retest=args.retest, first_runs=args.first_runs, rubric_set=args.rubric, arms=args.arms,
        reply_only=args.reply_only,
    )  # fmt: skip
    print(json.dumps(result))
    return 1 if result.get("errors") else 0


def cmd_retest(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    result = retest.compare(edition, args.model or config["judge"]["model"], args.retest)
    print(json.dumps(result, indent=2))
    return 0 if result["answers"] else 1


def cmd_controls(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    result = controls.report(edition, config, load_tasks(), judge_model=args.model, reply_only=args.reply_only)
    print(json.dumps(result, indent=2, default=str))
    return 0


def cmd_robustness(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    out = robustness.report(edition, config, load_tasks())
    print(f"wrote results/{edition}/robustness/summary.md ({len(out['specification_curve'])} specifications)")
    return 0


def cmd_summarize(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    result = summarize.summarize(
        edition,
        load_contestants(),
        config,
        tasks=load_tasks(rubric_set=args.rubric),
        judge_model=args.model,
        readme=args.readme,
        rubric_set=args.rubric,
    )
    print(f"results/{edition}/summary.md: {result['beats']} of {result['repos']} repos beat Claude alone")
    return 0


def cmd_calibrate(args) -> int:
    config = load_config()
    edition = args.edition or config["edition"]
    if args.action == "sample":
        model = args.model or config["judge"]["model"]
        sheet = calibrate.sample(edition, load_tasks(), model, n=args.n, seed=args.seed, executor=config["executor"])
        print(json.dumps(sheet))
        return 0
    result = calibrate.score(edition, args.model or config["judge"]["model"], tasks=load_tasks())
    print(json.dumps(result))
    return 0 if result["passes"] else 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="python -m harness", description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp, runs=False):
        sp.add_argument("--edition", help="edition folder name (default: config.yaml)")
        sp.add_argument("--arms", nargs="+", metavar="ID", help=f"arm ids ({BASELINE} or contestant ids)")
        sp.add_argument("--tasks", nargs="+", metavar="TXX", help="task ids, e.g. T01 T12")
        sp.add_argument("--pilot", action="store_true", help="the pilot set from config.yaml")
        if runs:
            sp.add_argument("--runs", type=int, help="runs per task (default: config)")

    ch = sub.add_parser("check", help="validate config, contestants, tasks and the claude version")
    ch.add_argument("--offline", action="store_true", help="data only: skip the claude version check (CI)")
    ch.set_defaults(func=cmd_check)
    f = sub.add_parser("fetch", help="clone contestants at their pinned commit")
    f.add_argument("--arms", nargs="+", metavar="ID")
    f.set_defaults(func=cmd_fetch)
    b = sub.add_parser("build", help="build arms (plugins or proxies) without running")
    common(b)
    b.set_defaults(func=cmd_build)
    r = sub.add_parser("run", help="run arms × tasks × runs through claude plugin eval (resumable)")
    common(r, runs=True)
    r.add_argument("--baseline-from", metavar="EDITION", help="reuse matching baseline runs of another edition")
    r.add_argument("--skills-only", action="store_true", help="run each repo's skills-only variant (diagnostic arm)")
    r.add_argument("--controls", nargs="*", metavar="ID", help="run the control arms of controls.yaml (all, or these)")
    r.add_argument(
        "--forced",
        action="store_true",
        help="run each repo with its mapped skills forced, on the tasks it maps a skill to (diagnostic arm)",
    )
    r.set_defaults(func=cmd_run)
    pc = sub.add_parser(
        "proxy-check", help="trigger rate of a bare-skills repo installed in .claude/skills vs its proxy"
    )
    pc.add_argument("--arm", required=True, help="a contestant with install.mode skills")
    pc.add_argument("--task", required=True, help="a task id, e.g. T01")
    pc.add_argument("--edition", help="edition holding the proxy arm's runs of that task (default: config)")
    pc.add_argument("--runs", type=int, default=3)
    pc.set_defaults(func=cmd_proxy_check)
    j = sub.add_parser("judge", help="blind rubric judging, 0-10 (Claude account, OpenRouter or Jev; cached)")
    j.add_argument("--edition")
    j.add_argument("--dry-run", action="store_true", help="count calls, no call")
    j.add_argument(
        "--model",
        help="judge model (default: config judge.model); claude-* on the Claude account, vendor/model on OpenRouter",
    )
    j.add_argument("--retest", type=int, metavar="K", help="ask the same judge again, into <model>--retestK/")
    j.add_argument("--first-runs", type=int, metavar="N", help="judge only runs 1..N of each arm and task")
    j.add_argument("--arms", nargs="+", metavar="ID", help="judge only these arms (e.g. baseline and one repo)")
    j.add_argument("--rubric", choices=sorted(RUBRIC_SETS), default="main",
                   help="main: the 10-criterion rubric; quality: the 3 PM-quality criteria (quality.md)")  # fmt: skip
    j.add_argument("--reply-only", action="store_true",
                   help="tools-enabled arms: the reply alone, without the files, into <judge>--reply/")  # fmt: skip
    j.set_defaults(func=cmd_judge)
    rt = sub.add_parser("retest", help="judge consistency: compare a --retest pass with the main pass")
    rt.add_argument("--edition")
    rt.add_argument("--model", help="judge (default: config judge.model)")
    rt.add_argument("--retest", type=int, default=2, metavar="K")
    rt.set_defaults(func=cmd_retest)
    co = sub.add_parser("controls", help="the control arms' report (controls.yaml), apart from Table 1")
    co.add_argument("--edition")
    co.add_argument("--model", help="whose scores (default: config judge.model)")
    co.add_argument("--reply-only", action="store_true", help="scores from a --reply-only judging pass")
    co.set_defaults(func=cmd_controls)

    ro = sub.add_parser("robustness", help="robustness checks on existing runs and verdicts (no new call)")
    ro.add_argument("--edition")
    ro.set_defaults(func=cmd_robustness)

    s = sub.add_parser("summarize", help="runs.csv, eval_cost.csv, summary.md")
    s.add_argument("--edition")
    s.add_argument("--readme", action="store_true", help="also refresh Table 1 in README.md")
    s.add_argument("--model", help="whose scores to summarize (default: config judge.model)")
    s.add_argument("--rubric", choices=sorted(RUBRIC_SETS), default="main", help="main or quality")
    s.set_defaults(func=cmd_summarize)

    k = sub.add_parser(
        "calibrate", help="blind sheet of judged answers for a person, then judge-human agreement per criterion"
    )
    k.add_argument("action", choices=["sample", "score"])
    k.add_argument("--edition")
    k.add_argument("--n", type=int, default=calibrate.MIN_ANSWERS, help="answers on the sheet")
    k.add_argument("--seed", type=int, default=0)
    k.add_argument("--model", help="judge whose scores are calibrated (default: config judge.model)")
    k.set_defaults(func=cmd_calibrate)

    args = p.parse_args(argv)
    try:
        return args.func(args)
    except DataError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
