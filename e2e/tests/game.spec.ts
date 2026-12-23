import { expect, test } from '@playwright/test';
import { addTicket, createGame, expectNoA11yViolations, joinAsSecondPlayer, vote } from './helpers';

test.describe('A planning session', () => {
  test('two players vote, reveal and vote again', async ({ page, browser }) => {
    const gameId = await createGame(page);
    await addTicket(page, 'OPP-1 Login page');
    await expect(page.getByRole('heading', { name: /OPP-1 Login page/ })).toBeVisible();

    const player = await joinAsSecondPlayer(browser, gameId);
    await expect(player.getByRole('heading', { name: /OPP-1 Login page/ })).toBeVisible();

    await vote(page, '3');
    await vote(player, '8');

    // Before the reveal the host only sees that the other player voted, not the card.
    await expect(page.getByRole('button', { name: 'Reveal cards' })).toBeVisible();
    await expect(page.locator('app-vote-results')).toHaveCount(0);

    await page.getByRole('button', { name: 'Reveal cards' }).click();
    for (const p of [page, player]) {
      const results = p.locator('app-vote-results');
      await expect(results).toBeVisible();
      await expect(results).toContainText('3');
      await expect(results).toContainText('8');
    }

    await page.getByRole('button', { name: 'Vote again' }).click();
    await expect(page.locator('app-vote-results')).toHaveCount(0);
    await expect(player.locator('app-vote-results')).toHaveCount(0);
    await expect(player.getByRole('button', { name: 'Vote 5', exact: true })).toBeEnabled();

    await player.context().close();
  });

  test('the host and the players get the deck chosen when the game was created', async ({ page, browser }) => {
    const gameId = await createGame(page, 'Sprint 43', 'Powers of 2');
    await addTicket(page, 'OPP-3 Deck');
    const player = await joinAsSecondPlayer(browser, gameId);

    // OPP-112: the host used to keep the default Fibonacci deck.
    for (const p of [page, player]) {
      await expect(p.getByRole('button', { name: 'Vote 64', exact: true })).toBeVisible();
      await expect(p.getByRole('button', { name: 'Vote 13', exact: true })).toHaveCount(0);
    }

    await player.context().close();
  });

  test('in the Teams tab the game has no site header or footer', async ({ page }) => {
    const gameId = await createGame(page, 'Teams tab');
    await page.goto(`/game/${gameId}?embed=teams`);
    await expect(page.getByRole('button', { name: 'New ticket' }).first()).toBeVisible();
    await expect(page.locator('app-header')).toHaveCount(0);
    await expect(page.locator('app-footer')).toHaveCount(0);
  });

  test('the Teams tab setup page explains itself outside Teams', async ({ page }) => {
    await page.goto('/teams/config');
    await expect(page.getByRole('alert')).toContainText('Microsoft Teams');
  });

  test('the host imports tickets from a pasted list', async ({ page }) => {
    await createGame(page);
    await page.getByRole('button', { name: /Import/ }).first().click();
    const dialog = page.getByRole('dialog');
    await dialog.getByLabel('Paste tickets').fill('OPP-10 Search\nOPP-11 Filters | By date and owner\nOPP-12 Saved views');
    await dialog.getByRole('button', { name: 'Import 3 tickets' }).click();
    await expect(dialog).toBeHidden();

    for (const name of ['OPP-10 Search', 'OPP-11 Filters', 'OPP-12 Saved views']) {
      await expect(page.getByText(name).first()).toBeVisible();
    }
  });

  test('the shared timer runs for everyone and the host can stop it', async ({ page, browser }) => {
    const gameId = await createGame(page);
    await addTicket(page, 'OPP-2 Timer');
    const player = await joinAsSecondPlayer(browser, gameId);

    const hostTimer = page.getByRole('group', { name: 'Voting timer' });
    await hostTimer.getByRole('button', { name: 'Start' }).click();
    await expect(hostTimer.getByRole('button', { name: 'Stop' })).toBeVisible();
    await expect(player.getByRole('group', { name: 'Voting timer' })).toBeVisible();

    await hostTimer.getByRole('button', { name: 'Stop' }).click();
    await expect(hostTimer.getByRole('button', { name: 'Start' })).toBeVisible();
    await expect(player.getByRole('group', { name: 'Voting timer' })).toBeHidden();

    await player.context().close();
  });

  test('the host exports the results as a PDF', async ({ page }) => {
    await createGame(page, 'Export check');
    await addTicket(page, 'OPP-3 Report');
    await vote(page, '5');
    await page.getByRole('button', { name: 'Reveal cards' }).click();
    await expect(page.locator('app-vote-results')).toBeVisible();

    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export PDF' }).click();
    const file = await download;
    expect(file.suggestedFilename()).toMatch(/\.pdf$/);
  });

  test('the game room has no WCAG 2 A/AA violations', async ({ page }) => {
    await createGame(page, 'Accessibility check');
    await addTicket(page, 'OPP-4 Accessible room');
    await expectNoA11yViolations(page);
  });
});

test.describe('The import dialog', () => {
  // The service worker sends the requests itself, past page.route.
  test.use({ serviceWorkers: 'block' });

  for (const [width, colorScheme] of [[1280, 'light'], [360, 'dark']] as const) {
    test(`every import source is visible without scrolling at ${width}px (${colorScheme})`, async ({ page }) => {
      await page.setViewportSize({ width, height: 800 });
      await page.emulateMedia({ colorScheme });
      // The test backend has no tracker secrets: switch the trackers on in its answer.
      await page.route('**/graphql', async (route) => {
        if (!/\btrackers\s*\{/.test(route.request().postData() ?? '')) return route.fallback();
        const response = await route.fetch();
        const json = await response.json();
        for (const tracker of json.data.trackers) tracker.enabled = true;
        await route.fulfill({ response, json });
      });
      await createGame(page);
      await page.getByRole('button', { name: /Import/ }).first().click();
      const dialog = page.getByRole('dialog');
      for (const name of ['Paste a list', 'Upload a file', 'From Jira', 'From GitHub', 'From Linear', 'From Azure DevOps']) {
        await expect(dialog.getByRole('tab', { name })).toBeInViewport({ ratio: 1 });
      }
      await dialog.getByRole('tab', { name: 'From Azure DevOps' }).click();
      await expect(dialog.getByRole('button', { name: 'Connect Azure DevOps' })).toBeVisible();
      await expectNoA11yViolations(page);
    });
  }
});
