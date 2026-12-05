"""Alembic environment for the CodePilot Flask application.

Flask-Migrate executes this module inside the application context, so the target
metadata and database URL are read from the ``migrate`` extension instead of
being hard-coded in ``alembic.ini``.
"""
from __future__ import annotations

import logging
from logging.config import fileConfig

from alembic import context
from flask import current_app

config = context.config
fileConfig(config.config_file_name)
log = logging.getLogger("alembic.env")


def _migrate_db():
    return current_app.extensions["migrate"].db


def _engine():
    db = _migrate_db()
    try:
        return db.get_engine()
    except (TypeError, AttributeError):
        return db.engine


def _engine_url() -> str:
    url = _engine().url
    try:
        return url.render_as_string(hide_password=False).replace("%", "%%")
    except AttributeError:
        return str(url).replace("%", "%%")


config.set_main_option("sqlalchemy.url", _engine_url())


def _target_metadata():
    db = _migrate_db()
    if hasattr(db, "metadatas"):
        return db.metadatas[None]
    return db.metadata


def _skip_empty_autogenerate(ctx, revision, directives):
    if getattr(config.cmd_opts, "autogenerate", False):
        script = directives[0]
        if script.upgrade_ops.is_empty():
            directives[:] = []
            log.info("No schema changes detected.")


def _run_offline() -> None:
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=_target_metadata(),
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def _run_online() -> None:
    conf_args = dict(current_app.extensions["migrate"].configure_args)
    conf_args.setdefault("process_revision_directives", _skip_empty_autogenerate)
    with _engine().connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=_target_metadata(),
            **conf_args,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    _run_offline()
else:
    _run_online()
