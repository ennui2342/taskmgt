"""Step definitions for task_detail.feature"""
import httpx
from pytest_bdd import when, then, scenarios, parsers
from .steps import *  # shared steps

scenarios("features/task_detail.feature")


@when('I visit the All Tasks view')
def visit_all(page, server_url):
    page.goto(f"{server_url}/view/all")
    page.wait_for_selector(".task-list")


@then(parsers.parse('the detail panel shows priority "{priority}"'))
def detail_shows_priority(page, priority):
    assert priority in page.locator(".detail-panel").inner_text()


@then(parsers.parse('the detail panel shows location "{location}"'))
def detail_shows_location(page, location):
    assert location in page.locator(".detail-panel").inner_text()


@then(parsers.parse('the detail panel shows tag "{tag}"'))
def detail_shows_tag(page, tag):
    assert tag in page.locator(".detail-panel").inner_text()


@then(parsers.parse('the detail panel shows full text "{text}"'))
def detail_shows_full_text(page, text):
    assert text in page.locator(".detail-full-text code").inner_text()


def _task_id(server_url, title):
    """Look up a task's UUID (what a Discord link carries) via the proxied API."""
    tasks = httpx.get(f"{server_url}/tasks").json()
    return next(t["id"] for t in tasks if title in t["text"])


@when(parsers.parse('I open the All Tasks view with a deep link to "{title}"'))
def visit_deep_link(page, server_url, title):
    page.goto(f"{server_url}/view/all?task={_task_id(server_url, title)}")
    page.wait_for_selector(".detail-header")


@when(parsers.parse('I open the All Tasks view on a phone with a deep link to "{title}"'))
def visit_deep_link_mobile(page, server_url, title):
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(f"{server_url}/view/all?task={_task_id(server_url, title)}")
    page.wait_for_selector(".mobile-shell .detail-header")


@then(parsers.parse('the mobile detail pane shows "{text}"'))
def mobile_detail_shows(page, text):
    header = page.locator(".mobile-shell .detail-header")
    assert text in header.inner_text()
    # The detail pane (third of three) is the one on screen
    transform = page.locator(".mobile-shell > div").first.get_attribute("style")
    assert "translateX(-200vw)" in transform
