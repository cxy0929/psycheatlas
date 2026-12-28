"""Run with a local atlas server on port 8000 and Playwright installed."""
import subprocess

from playwright.sync_api import sync_playwright, expect

URL = 'http://127.0.0.1:8000/'
ROUTES = ('home all new theories studies clinical therapy measures methods studio '
          'saved lab pairs compare sources quality graph/safety-planning').split()


def check(browser, width):
    mobile = width < 980
    page = browser.new_page(viewport={'width': width, 'height': 850},
                            is_mobile=mobile, has_touch=mobile)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.set_default_timeout(4000)
    # Load the production commit at the same origin before switching to the candidate.
    original = subprocess.check_output(['git', 'show', '86691f3:index.html'])
    page.route(URL, lambda route: route.fulfill(body=original, content_type='text/html; charset=utf-8'), times=1)
    page.goto(URL + '#c/token-economy')
    expect(page.locator('.asidefoot')).to_contain_text('2.3')
    expect(page.locator('.study-note')).to_have_count(0)
    progress = page.evaluate("""() => {
        P.marks = ['token-economy', 'working-memory'];
        P.learned = ['token-economy'];
        P.notes = {'token-economy': 'Revision note 中文'};
        P.decks = {exam: P.marks.slice()};
        P.history = [{date:'2026-01-01',scope:'exam',score:3,total:4}];
        P.weak = {'token-economy': 1};
        P.schedule = {'working-memory': {due:123456,days:2}};
        if (!save()) throw Error('could not save baseline data');
        return P;
    }""")
    page.reload()
    expect(page.locator('.study-note')).to_contain_text('Independent academic review pending')
    expect(page.locator('#note')).to_have_value('Revision note 中文')
    assert page.evaluate('P') == progress
    assert page.evaluate("JSON.parse(localStorage.getItem('psycheAtlas.v2'))") == progress
    for route in ROUTES:
        response = page.goto(URL + '?' + route + '#' + route)
        assert response.status == 200
        if route == 'new':
            expect(page.locator('#results a').first).to_be_visible()
        if route == 'quality':
            expect(page.locator('main')).to_contain_text('2.3.1')
        assert len(page.locator('main').inner_text()) > 20, route
        assert page.evaluate('document.documentElement.scrollWidth') <= width, route
    page.goto(URL + '?test#home')
    if mobile:
        page.click('#menu')
        page.locator('#nav a[href="#all"]').click()
        expect(page.locator('#results')).to_be_visible()
    page.click('#theme')
    page.click('#lang')
    page.fill('#search', '人格解体')
    page.keyboard.press('Enter')
    expect(page.locator('main h1')).to_have_text('Depersonalisation')
    expect(page.locator('main .hint[lang="zh-Hans"]').first).to_contain_text('译文草稿')
    expect(page.locator('main')).to_contain_text('Partial support')
    page.fill('#note', 'Temporary test note')
    page.click('[data-action="note"]')
    page.click('[data-action="mark"]')
    page.reload()
    expect(page.locator('#note')).to_have_value('Temporary test note')
    expect(page.locator('[data-action="mark"]')).to_contain_text('Saved')
    page.goto(URL + '?checked#c/token-economy')
    expect(page.locator('main')).to_contain_text('Source checked')
    expect(page.locator('main a[href*="osbooks-psychology"]').first).to_be_visible()
    page.goto(URL + '?pair#pairs')
    page.fill('#pairSearch', 'safety planning')
    page.locator('#pairResults a').filter(has_text='Risk assessment').first.click()
    page.click('#revealPair')
    expect(page.locator('#pairAnswer')).to_contain_text('agreed actions')
    page.goto(URL + '?check#quality')
    expect(page.locator('main')).to_contain_text('Chinese texts reviewed')
    assert not errors, errors
    print(width, 'passed', len(ROUTES), 'routes and interactive checks')
    page.close()


if __name__ == '__main__':
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path='/usr/bin/chromium')
        for width in (1440, 320, 390, 768):
            check(browser, width)
        browser.close()
