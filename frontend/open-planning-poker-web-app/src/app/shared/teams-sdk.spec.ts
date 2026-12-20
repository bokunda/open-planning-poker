import {
  TeamsSdk, canShareToStage, followTeamsTheme, initializeTeams, isMeetingSidePanel, loadTeamsSdk, resetTeamsSdk,
  shareToStage, themeFromTeams,
} from './teams-sdk';

function fakeTeams(overrides: { initialize?: () => Promise<void>; theme?: string; meeting?: TeamsSdk['meeting'] } = {}) {
  let themeHandler: ((theme: string) => void) | undefined;
  const teams = {
    app: {
      initialize: vi.fn(overrides.initialize ?? (() => Promise.resolve())),
      notifySuccess: vi.fn(),
      getContext: vi.fn(() => Promise.resolve({ app: { theme: overrides.theme ?? 'default' }, page: { frameContext: 'sidePanel' } })),
      registerOnThemeChangeHandler: vi.fn((h: (theme: string) => void) => themeHandler = h),
    },
    pages: { config: { setValidityState: vi.fn(), registerOnSaveHandler: vi.fn(), setConfig: vi.fn() } },
    meeting: overrides.meeting,
  };
  return { teams: teams as unknown as TeamsSdk, raw: teams, changeTheme: (t: string) => themeHandler?.(t) };
}

describe('teams-sdk', () => {
  afterEach(() => {
    resetTeamsSdk();
    delete (window as unknown as { microsoftTeams?: unknown }).microsoftTeams;
    vi.useRealTimers();
  });

  it('reuses an SDK that is already on the page', async () => {
    const { teams } = fakeTeams();
    (window as unknown as { microsoftTeams: TeamsSdk }).microsoftTeams = teams;
    await expect(loadTeamsSdk()).resolves.toBe(teams);
  });

  it('initializes, then tells Teams the page loaded', async () => {
    const { teams, raw } = fakeTeams();
    await initializeTeams(teams, 100);
    expect(raw.app.initialize).toHaveBeenCalled();
    expect(raw.app.notifySuccess).toHaveBeenCalledTimes(1);
  });

  it('gives up outside Teams, where initialize never answers', async () => {
    vi.useFakeTimers();
    const { teams, raw } = fakeTeams({ initialize: () => new Promise(() => {}) });
    const result = initializeTeams(teams, 100);
    const assertion = expect(result).rejects.toThrow('not in Teams');
    await vi.advanceTimersByTimeAsync(100);
    await assertion;
    expect(raw.app.notifySuccess).not.toHaveBeenCalled();
  });

  it('maps the Teams themes to light and dark', () => {
    expect(themeFromTeams('default')).toBe('light');
    expect(themeFromTeams('dark')).toBe('dark');
    expect(themeFromTeams('contrast')).toBe('dark');
    expect(themeFromTeams(undefined)).toBe('light');
  });

  it('follows the Teams theme and its changes', async () => {
    const { teams, changeTheme } = fakeTeams({ theme: 'dark' });
    const applied: string[] = [];
    await followTeamsTheme(teams, mode => applied.push(mode));
    changeTheme('default');
    changeTheme('contrast');
    expect(applied).toEqual(['dark', 'light', 'dark']);
  });

  it('knows the meeting side panel', () => {
    expect(isMeetingSidePanel({ page: { frameContext: 'sidePanel' } })).toBe(true);
    expect(isMeetingSidePanel({ page: { frameContext: 'content' } })).toBe(false);
    expect(isMeetingSidePanel({ page: { frameContext: 'meetingStage' } })).toBe(false);
    expect(isMeetingSidePanel({})).toBe(false);
  });

  it('shares to the stage only with permission', async () => {
    const yes = fakeTeams({ meeting: {
      getAppContentStageSharingCapabilities: cb => cb(null, { doesAppHaveSharePermission: true }),
      shareAppContentToStage: vi.fn(),
    } });
    const no = fakeTeams({ meeting: {
      getAppContentStageSharingCapabilities: cb => cb(null, { doesAppHaveSharePermission: false }),
      shareAppContentToStage: vi.fn(),
    } });
    const failing = fakeTeams({ meeting: {
      getAppContentStageSharingCapabilities: cb => cb({ errorCode: 1000 }, null),
      shareAppContentToStage: vi.fn(),
    } });
    expect(await canShareToStage(yes.teams)).toBe(true);
    expect(await canShareToStage(no.teams)).toBe(false);
    expect(await canShareToStage(failing.teams)).toBe(false);
    expect(await canShareToStage(fakeTeams().teams)).toBe(false);
  });

  it('shares the given URL and reports failures', async () => {
    const share = vi.fn((cb: (e: { errorCode: number; message?: string } | null, r: boolean | null) => void, url: string) =>
      url.endsWith('ok') ? cb(null, true) : cb({ errorCode: 501, message: 'not allowed' }, null));
    const { teams } = fakeTeams({ meeting: { getAppContentStageSharingCapabilities: vi.fn(), shareAppContentToStage: share } });
    await expect(shareToStage(teams, 'https://app/ok')).resolves.toBeUndefined();
    expect(share).toHaveBeenCalledWith(expect.any(Function), 'https://app/ok');
    await expect(shareToStage(teams, 'https://app/bad')).rejects.toThrow('not allowed');
  });
});
