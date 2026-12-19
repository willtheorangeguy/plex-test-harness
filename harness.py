kind = "plex"
port = 32400
import os, sys, uuid, subprocess as sp, json, shutil, re, secrets
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
env = os.environ
action = sys.argv[1]
if action == "verify":
    jobs = [
        sp.Popen([sys.executable, __file__, "test"], env={**env, "HARNESS_PROJECT": ""})
        for _ in range(2)
    ]
    sys.exit(max(j.wait() for j in jobs))
test = action == "test"
name = env.get("HARNESS_PROJECT") or ("t" + uuid.uuid4().hex[:10] if test else "dev")
if not re.fullmatch("[a-z0-9]+", name) or name == "build" or (test and name == "dev"):
    raise SystemExit("Invalid or reserved HARNESS_PROJECT")
project = kind + "harness" + name
env["RUN"] = name
run = Path("runtime") / name
client = run / "client"
plugins = run / "plugins"
report = Path("reports") / name
for p in [client, plugins, report]:
    p.mkdir(parents=True, exist_ok=True)
cmd = ["docker", "compose", "-p", project, "-f", "compose.yaml"]
if env.get("COMPOSE_OVERRIDE"):
    cmd += ["-f", env["COMPOSE_OVERRIDE"]]
interactive = not test and name == "dev"
if interactive:
    cmd += ["-f", "ui.yaml"]


def dc(*args):
    sp.run(cmd + list(args), check=True, timeout=650)


def logs():
    raw = sp.run(
        cmd + ["logs", "--no-color", "server"], capture_output=True
    ).stdout.decode(errors="replace")
    safe = "\n".join(
        re.findall(
            r"(?i)\b(?:error|warning|fatal|started|scanning|ready|finished|listening)\b",
            raw,
        )
    )
    (report / "events.log").write_text(safe)
    print(safe[-200:])


def reset():
    dc("down", "-v", "--remove-orphans")
    shutil.rmtree(run)
    for build in (
        Path("runtime/build") / name,
        Path("runtime/build") / (name + "-src"),
    ):
        if build.exists():

            def unlock(fn, path, err):
                os.chmod(path, 0o700)
                fn(path)

            shutil.rmtree(build, onerror=unlock)


if action == "reset":
    reset()
    sys.exit()
if action == "down":
    dc("down")
    sys.exit()
if action == "logs":
    logs()
    sys.exit()
assert action in ("up", "seed", "test")
print(project, flush=True)
result = {"project": project, "passed": False}


def runner(script):
    result["phase"] = script
    dc("run", "--rm", "runner", script)


try:
    if not (run / "secret").exists():
        (run / "secret").write_text(secrets.token_hex(16))
    if action != "seed":
        dc("build")
        dc("run", "--rm", "fixtures")
        if env.get("PLEX_CLAIM"):
            if not interactive or not env.get("PLEX_TOKEN"):
                raise SystemExit("Claim requires interactive up and PLEX_TOKEN")
            dc("-f", "claim.yaml", "up", "-d", "server")
            runner("claimed.py")
        dc("up", "-d", "server")
    runner("seed.py")
    cid = sp.check_output(cmd + ["ps", "-q", "server"], text=True).strip()
    image = sp.check_output(
        ["docker", "inspect", "--format", "{{.Config.Image}}", cid], text=True
    ).strip()
    result.update(
        image=image,
        architecture=sp.check_output(
            ["docker", "info", "--format", "{{.Architecture}}"], text=True
        ).strip(),
    )
    result["version"] = (client / "version").read_text().strip()
    result["fixtures"] = json.loads((client / "input.json").read_text())["expected"]
    if test:
        before = json.loads((client / "input.json").read_text())["expected"]
        runner("seed.py")
        assert before == json.loads((client / "input.json").read_text())["expected"], (
            "fixture drift"
        )
        if env.get("TEST_HOOK"):
            if kind in ("plex", "audiobookshelf"):
                dc("run", "--rm", "integration")
            shutil.copyfile(env["TEST_HOOK"], client / "test.py")
            runner("/client/test.py")
        else:
            output = client / "result.json"

            def check():
                if not output.exists():
                    raise ValueError("missing integration output")
                assert json.loads(output.read_text()) == before, (
                    "incorrect integration output"
                )

            result["phase"] = "integration"
            output.unlink(missing_ok=True)
            try:
                check()
            except ValueError as exc:
                assert str(exc) == "missing integration output"
            else:
                raise AssertionError("negative control")
            result["negative"] = "missing integration output"
            dc("run", "--rm", "integration")
            check()
    if interactive and action == "up":
        dc("up", "-d", "ui")
    result["phase"] = "complete"
    result["passed"] = True
finally:
    (report / "result.json").write_text(json.dumps(result))
    try:
        logs()
    finally:
        if test and (result["passed"] or env.get("KEEP_ON_FAILURE") != "1"):
            reset()
