import nox


@nox.session
def format(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run("isort", ".")
    session.run("ruff", "format")
    session.run("deno", "fmt", "**/*.md", external=True)


@nox.session
def tests(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run("pytest")


@nox.session
def lint(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run("mypy", ".")
    session.run("ruff", "check")


@nox.session
def docs(session: nox.Session) -> None:
    session.install(".[dev]")
    session.run("sphinx-build", "-M", "html", "docs/source", "docs/build")
