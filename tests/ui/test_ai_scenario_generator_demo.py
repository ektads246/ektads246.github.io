import pytest
from playwright.sync_api import expect

SCENARIOS_API = "https://ektads246-github-io.onrender.com/scenarios"

UNKNOWN_EMAIL_SCENARIO = "Unknown email"
VALID_EMAIL_SCENARIO = "Valid email"
REQUIREMENT = "Users can reset their password"
ONE_MISSED_MESSAGE = "You'd have missed 1 of 2."
TWO_MISSED_MESSAGE = "You'd have missed 2 of 2."
ZERO_MISSED_MESSAGE = "You'd have missed 0 of 2."


@pytest.fixture
def page_with_scenarios(page):
    page.route(SCENARIOS_API, lambda route: route.fulfill(
        json={"scenarios": ["Valid email", "Unknown email"]},
        headers={"Access-Control-Allow-Origin": "*"},
    ))
    page.goto("/demos/ai-scenario-generator/")
    page.get_by_label("Requirement").fill(REQUIREMENT)
    page.get_by_role("button", name="Generate scenarios").click()
    expect(page.get_by_role("checkbox")).to_have_count(2)
    return page

def click_suggest_link(page):
    suggest_link = page.get_by_role("link", name="Did I miss one?")
    suggest_link.evaluate(
        "link => link.addEventListener('click', event => event.preventDefault())"
    )
    
    suggest_link.click()

def test_ticked_scenarios_message_appears_when_first_scenario_is_ticked(page_with_scenarios):
    page_with_scenarios.get_by_label(UNKNOWN_EMAIL_SCENARIO).check()

    expect(page_with_scenarios.get_by_text(ONE_MISSED_MESSAGE)).to_be_visible()

def test_ticked_scenarios_count_is_updated_when_more_scenarios_are_ticked(page_with_scenarios):
    page_with_scenarios.get_by_label(UNKNOWN_EMAIL_SCENARIO).check()
    expect(page_with_scenarios.get_by_text(ONE_MISSED_MESSAGE)).to_be_visible()

    page_with_scenarios.get_by_label(VALID_EMAIL_SCENARIO).check()

    expect(page_with_scenarios.get_by_text(TWO_MISSED_MESSAGE)).to_be_visible()

def test_ticked_scenarios_count_becomes_0_when_all_scenarios_are_unticked(page_with_scenarios):
    page_with_scenarios.get_by_label(UNKNOWN_EMAIL_SCENARIO).check()
    expect(page_with_scenarios.get_by_text(ONE_MISSED_MESSAGE)).to_be_visible()

    page_with_scenarios.get_by_label(UNKNOWN_EMAIL_SCENARIO).uncheck()

    expect(page_with_scenarios.get_by_text(ZERO_MISSED_MESSAGE)).to_be_visible()


def test_clicking_suggest_link_shows_email_draft(page_with_scenarios):
    draft = page_with_scenarios.locator("#draft-text")
    expect(draft).to_be_hidden()

    click_suggest_link(page_with_scenarios)

    expect(draft).to_be_visible()

def test_clicking_copy_button_copies_email_draft_to_clipboard(page_with_scenarios):
    page = page_with_scenarios
    page.context.grant_permissions(["clipboard-read", "clipboard-write"])

    click_suggest_link(page)
    
    page.get_by_role("button", name="Copy message").click()

    expect(page.get_by_text("Copied!")).to_be_visible()
    copied_text = page.evaluate("navigator.clipboard.readText()")
    assert REQUIREMENT in copied_text

