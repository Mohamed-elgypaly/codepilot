"""Integration tests for CodePilot Shield UI, API, and import automation."""

import io
import zipfile

from app.extensions import db
from app.models import Notification, Project, ProjectFile, Workspace
from app.models.activity_event import EVENT_SECURITY_SCAN_RUN, ActivityEvent
from app.models.project import SOURCE_ARCHIVE, STATUS_READY

WEBSHELL = "<?php eval($_POST['cmd']); ?>"


def _setup(app, make_user, login):
    user = make_user(username="shielduser", email="shield@example.com")
    login(email="shield@example.com")
    workspace = Workspace(user_id=user.id, name="Shield workspace")
    db.session.add(workspace)
    db.session.commit()
    project = Project(
        workspace_id=workspace.id,
        user_id=user.id,
        name="Demo",
        source=SOURCE_ARCHIVE,
        status=STATUS_READY,
        file_count=1,
        total_size_bytes=len(WEBSHELL),
        indexed_at=db.func.now(),
    )
    db.session.add(project)
    db.session.commit()
    db.session.add(
        ProjectFile(
            project_id=project.id,
            path="shell.php",
            size=len(WEBSHELL),
            is_binary=False,
            language="PHP",
            content=WEBSHELL,
        )
    )
    db.session.commit()
    return workspace, project


def _zip_bytes(entries):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, content in entries:
            archive.writestr(name, content)
    return buffer.getvalue()


class TestShieldApi:
    def test_scan_reports_confirmed_webshell(self, client, app, make_user, login):
        _, project = _setup(app, make_user, login)
        response = client.get(f"/workspaces/api/projects/{project.id}/security-scan")
        assert response.status_code == 200
        data = response.get_json()
        assert data["risk_level"] == "critical"
        assert data["files_scanned"] == 1
        confirmed = [item for item in data["findings"] if item["confidence"] == "confirmed"]
        assert any(item["rule_id"] == "PHP-WEBSHELL-EVAL" for item in confirmed)


class TestShieldUi:
    def test_project_explorer_exposes_shield_tab(self, client, app, make_user, login):
        workspace, project = _setup(app, make_user, login)
        response = client.get(f"/workspaces/{workspace.id}/projects/{project.id}")
        assert response.status_code == 200
        assert b'data-tab="security"' in response.data
        assert b'id="tab-security"' in response.data
        assert b'id="security-scan-run"' in response.data


class TestAutomaticImportScan:
    def test_import_records_scan_activity_and_alert(self, client, app, make_user, login):
        user = make_user(username="importuser", email="import@example.com")
        login(email="import@example.com")
        workspace = Workspace(user_id=user.id, name="Import workspace")
        db.session.add(workspace)
        db.session.commit()
        payload = _zip_bytes([("shell.php", WEBSHELL)])
        response = client.post(
            f"/workspaces/api/workspaces/{workspace.id}/projects",
            data={"file": (io.BytesIO(payload), "project.zip")},
            content_type="multipart/form-data",
        )
        assert response.status_code == 201

        event = ActivityEvent.query.filter_by(event_type=EVENT_SECURITY_SCAN_RUN).one()
        assert event.event_metadata["risk_level"] == "critical"
        assert event.event_metadata["findings"] >= 1
        assert event.event_metadata["files_scanned"] == 1

        notification = Notification.query.filter_by(type="security_alert").one()
        assert notification.user_id == user.id
        assert "Critical risk" in notification.payload["title"]
        assert notification.link.endswith("?tab=security")
