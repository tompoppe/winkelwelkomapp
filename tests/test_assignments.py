"""US-501/502 manual assignment workflows."""
from datetime import timedelta
from unittest.mock import patch
from urllib.parse import urlencode

import pytest
from django.db import DatabaseError
from django.utils import timezone

from accounts.models import User
from accounts.roles import grant, revoke
from activities.models import ActivityTaskDefinition, MannedActivityTask
from planning.models import Assignment
from volunteers.models import Eligibility

pytestmark = pytest.mark.django_db


# US-104, US-105, US-109–US-111, US-201, US-501–US-505, US-603 — Keep the acting coordinator
# distinct from both candidates.
@pytest.fixture
def coordinator(client):
    user = User.objects.create_user("coord@example.org", name="Noor", status="approved")
    grant(user, "Coordinator")
    client.force_login(user)
    return user


# US-104, US-105, US-109–US-111, US-201, US-501–US-505, US-603 — Give both people eligibility for
# the same task so a replacement changes the occupant without changing capacity.
@pytest.fixture
def candidates(person, admin, task):
    for user in (person, admin):
        grant(user, "Volunteer")
        user.volunteer.tasks.add(task.definition)
    return person.volunteer, admin.volunteer


# US-104, US-105, US-109–US-111, US-201, US-301–US-305, US-308, US-501–US-505, US-602–US-604 — Scope
# the route to a task and, for swaps and removals, its outgoing Volunteer.
def path(task, operation="assign", outgoing=None):
    prefix = f"/planning/{task.activity_id}/tasks/{task.pk}/"
    return prefix + (f"{outgoing.pk}/" if outgoing else "") + operation + "/"


# US-104, US-105, US-109–US-111, US-201, US-301–US-305, US-308, US-501–US-505, US-602–US-604 —
# Submit the genuine preview token so tests can vary saved data between review and confirmation.
def choice(client, url, candidate=None, **extra):
    page = client.get(url)
    assert page.status_code == 200
    data = {"confirmation": page.context["confirmation"], "confirm": page.context["operation"]}
    if candidate:
        data["volunteer"] = candidate.pk
    return data | extra


# US-104 AC-06, US-501 AC-01, AC-04, AC-05, AC-06, AC-08, US-503 AC-04, AC-05, US-504 AC-04,
# US-505 AC-11 — Projected warnings inform the decision without blocking an eligible placement.
def test_assign_with_projected_warnings(client, coordinator, task, candidates):
    first, second = candidates
    day = timezone.localdate(task.activity.start)
    first.availability.limits.create(month=day.replace(day=1), days=0)
    second.availability.dates.create(date=day)
    page = client.get("/planning/").content
    assert b"Vrijwilliger toewijzen" in page
    url = path(task)
    page = client.get(url)
    html = page.content.decode()
    assert len(page.context["candidates"]) == 2
    assert "Niet beschikbaar op" in html and "Maandmaximum overschreden" in html
    assert "Geen maandlimiet" in html and "Geen waarschuwingen" in html
    assert first.user.email not in html and second.user.email not in html
    data = choice(client, url, first)
    response = client.post(url, data, follow=True)
    html = response.content.decode()
    assert "Jos toegewezen" in html and "1/1 ingepland" in html
    assert "Maandmaximum overschreden" in html and "Niet beschikbaar op" in html
    assert "Vervangen" in html and "Verwijderen" in html
    assert "Vrijwilliger toewijzen" not in html
    assert task.assignments.get().volunteer == first
    assert b"al aan deze taak toegewezen" in client.post(url, data).content
    assert b"al volledig bezet" in client.post(url, data | {"volunteer": second.pk}).content
    assert task.assignments.count() == 1


# US-201 AC-06, US-501 AC-02, AC-03, AC-07, AC-09, US-502 AC-03, AC-08 — Match eligibility by
# retained identity and distinguish unavailable choices from a full task.
def test_retained_identity_and_empty_states(client, coordinator, task, candidates):
    first, second = candidates
    url = path(task)
    task.number_of_volunteers = 2
    task.save()
    definition = task.definition
    definition.name = "Andere naam"
    definition.save()
    assert len(client.get(url).context["candidates"]) == 2
    second.tasks.clear()
    definition.delete()
    unrelated = ActivityTaskDefinition.objects.create(name=task.name, definition="Nieuw")
    second.tasks.add(unrelated)
    assert [c["person"] for c in client.get(url).context["candidates"]] == [first]
    assert b"niet meer in aanmerking" in client.post(url, choice(client, url, second)).content
    assert client.post(url, choice(client, url, first)).status_code == 302
    for target in (url, path(task, "replace", first)):
        page = client.get(target).content.decode()
        assert "Alle vrijwilligers die voor deze taak in aanmerking komen, zijn al toegewezen." in page
        assert 'name="confirm"' not in page
    Eligibility.objects.filter(volunteer=first).delete()
    assert b"Er zijn geen vrijwilligers die voor deze taak in aanmerking komen." in client.get(url).content
    assert task.assignments.get().volunteer == first


# US-201 AC-05, US-502 AC-02, AC-08, AC-09, AC-10, AC-11, US-505 AC-11 — An interrupted swap must
# preserve the outgoing placement.
def test_replace_atomic_and_preserve_original(client, coordinator, task, candidates):
    first, second = candidates
    original = Assignment.objects.create(task=task, volunteer=first)
    url = path(task, "replace", first)
    page = client.get(url)
    assert [c["person"] for c in page.context["candidates"]] == [second]
    assert b"Vervanging bevestigen" in page.content
    data = choice(client, url, second)
    assert task.assignments.get() == original
    second.tasks.clear()
    assert b"niet meer in aanmerking" in client.post(url, data).content
    assert task.assignments.get().volunteer == first
    second.tasks.add(task.definition)
    first.tasks.clear()
    with patch("planning.views.saved_summary", side_effect=DatabaseError):
        failed = client.post(url, data)
        assert failed.status_code == 503
        assert b"De oorspronkelijke toewijzing is behouden." in failed.content
    assert task.assignments.get().volunteer == first
    response = client.post(url, data, follow=True)
    html = response.content.decode()
    assert "Jos vervangen door Anna" in html and "0 werkdagen ingepland" in html
    assert "1 werkdag ingepland" in html
    assert task.assignments.get().volunteer == second and task.unfilled == 0
    client.post(url, data)
    assert task.assignments.get().volunteer == second


# US-502 AC-10, AC-11 — Reject a changed candidate or a confirmation issued for a different
# placement.
def test_replace_stale_candidate_and_mismatched_confirmation(client, coordinator, task, candidates):
    first, second = candidates
    task.number_of_volunteers = 2
    task.save()
    Assignment.objects.create(task=task, volunteer=first)
    url = path(task, "replace", first)
    data = choice(client, url, second)
    Assignment.objects.create(task=task, volunteer=second)
    assert b"al aan deze taak toegewezen" in client.post(url, data).content
    assert b"planning is gewijzigd" in client.post(path(task, "remove", first), data).content
    assert task.filled == 2
    assert client.get(path(task).replace(f"/{task.activity_id}/tasks/", "/99999/tasks/")).status_code == 404


# US-502 AC-01, AC-03, AC-07, US-504 AC-06 — Cancellation preserves the placement and successful
# removal restores the original review scope.
def test_remove_confirm_cancel_and_restore_scope(client, coordinator, task, candidates):
    first, second = candidates
    task.number_of_volunteers = 2
    task.save()
    for person in candidates:
        Assignment.objects.create(task=task, volunteer=person)
    first.tasks.clear()
    review = "/planning/?month=" + timezone.localdate().strftime("%Y-%m") + "&open=1"
    url = path(task, "remove", first) + "?" + urlencode({"review": review})
    html = client.get(url).content.decode()
    assert "Jos verwijderen van Kassa?" in html and "Annuleren" in html
    assert client.post(url, choice(client, url, confirm="")).status_code == 200
    assert task.filled == 2
    response = client.post(url, choice(client, url))
    assert response.url == review + "#return"
    assert task.assignments.get().volunteer == second and task.unfilled == 1
    assert b"niet meer in aanmerking" in client.post(path(task), choice(client, path(task), first)).content


# US-104 AC-06, US-109 AC-01, US-110 AC-02, US-501 AC-02, AC-06, US-502 AC-06, US-603 AC-03, AC-11 —
# Enforce coordinator access even when the actor is also a potential volunteer.
def test_access_and_self_assignment(client, coordinator, candidates, task):
    first, second = candidates
    Assignment.objects.create(task=task, volunteer=first)
    urls = [path(task), path(task, "replace", first), path(task, "remove", first)]
    for user in [first.user, second.user]:
        client.force_login(user)
        for url in urls:
            assert client.get(url).status_code == client.post(url).status_code == 403
        assert b"Vervangen" not in client.get("/personal/planning/").content
    revoke(second.user, "Volunteer")
    assert client.post(urls[2]).status_code == 403
    client.force_login(coordinator)
    assert b"Vervangen" not in client.get(f"/assist/{first.pk}/planning/").content
    grant(coordinator, "Volunteer")
    url = urls[1]
    incoming = coordinator.volunteer
    assert b"niet meer in aanmerking" in client.post(url, choice(client, url, incoming)).content
    incoming.tasks.add(task.definition)
    assert client.post(url, choice(client, url, incoming)).status_code == 302
    assert task.assignments.get().volunteer == incoming


# US-501 AC-08, US-502 AC-01, AC-04, US-505 AC-01 — Show conflicts within one occurrence and return
# to the filtered review after saving.
def test_same_activity_preview_and_filtered_return(client, coordinator, candidates, task):
    first, second = candidates
    definition = task.activity.definition.tasks.exclude(pk=task.definition_id).first()
    first.tasks.add(definition)
    other = MannedActivityTask.objects.create(activity=task.activity, definition=definition,
                                             name=definition.name, number_of_volunteers=1)
    Assignment.objects.create(task=other, volunteer=first)
    url = path(task) + "?review=%2Fplanning%2F%3Fopen%3D1"
    html = client.get(url).content.decode()
    assert "Meerdere taken" in html and "Meerdere opdrachten" not in html and definition.name in html
    assert "Na toewijzing 1 werkdag" in html
    data = choice(client, url, first)
    response = client.post(url, data, headers={"Accept": "application/json"})
    assert response.json()["location"] == "/planning/?open=1#return"
    page = client.get(response.json()["location"]).content
    assert b"Jos toegewezen" in page and b"geselecteerde filters" in page
    remove = path(task, "remove", first)
    response = client.post(remove, choice(client, remove), follow=True)
    assert b"1 werkdag ingepland" in response.content
    assert first.assignments.get().task == other


# US-105 AC-01, US-111 AC-06, AC-07, US-501 AC-07 — Reject stale times and lost access, and
# distinguish a failed candidate read from an empty list.
def test_stale_interval_role_loss_and_unavailable_list(client, coordinator, task, candidates):
    first, second = candidates
    url = path(task)
    data = choice(client, url, first)
    activity = task.activity
    activity.start += timedelta(days=1)
    activity.end += timedelta(days=1)
    activity.save()
    assert b"planning is gewijzigd" in client.post(url, data).content
    data = choice(client, url, first)
    revoke(first.user, "Volunteer")
    assert b"niet meer in aanmerking" in client.post(url, data).content
    with patch("planning.views.candidate_list", side_effect=DatabaseError):
        response = client.get(url)
        assert response.status_code == 503
        assert b"niet beschikbaar" in response.content and b"geen vrijwilligers" not in response.content
    data = choice(client, url, second)
    grant(coordinator, "Volunteer")
    revoke(coordinator, "Coordinator")
    assert client.post(url, data).status_code == 403
    assert not task.assignments.exists()


# US-503 AC-03, US-505 AC-04. Supports US-502 AC-02 — Render one set of occupant actions for
# repeated links to the same person.
def test_duplicate_occupants_are_displayed_once(client, coordinator, task, candidates):
    first, second = candidates
    link = Assignment.objects.create(task=task, volunteer=first)
    # Legacy data cannot be inserted under the current uniqueness constraint.
    task._prefetched_objects_cache = {"assignments": [link, link, link]}
    assert task.filled == 1
    assert task.occupants == [{"volunteer": first, "ids": [link.pk] * 3}]


# US-501 AC-08. Supports US-505 AC-03 — Include overlapping work from the previous Belgian calendar
# day in the preview.
def test_preview_overlap_across_belgian_midnight(client, coordinator, candidates, task):
    from activities.models import Activity

    first, second = candidates
    midnight = timezone.localtime().replace(hour=0, minute=0, second=0, microsecond=0)
    task.activity.start = midnight
    task.activity.end = midnight + timedelta(hours=2)
    task.activity.save()
    other = Activity.objects.create(
        name="Vervoer", definition=task.activity.definition,
        start=midnight - timedelta(hours=2), end=midnight + timedelta(hours=1),
    )
    work = MannedActivityTask.objects.create(activity=other, definition=task.definition, name="Kassa", number_of_volunteers=1)
    Assignment.objects.create(volunteer=first, task=work)
    html = client.get(path(task)).content.decode()
    assert "Overlappende activiteiten: Vervoer (Kassa)" in html
    assert "22:00" in html and "01:00" in html
    assert "Meerdere opdrachten op dezelfde dag" not in html
