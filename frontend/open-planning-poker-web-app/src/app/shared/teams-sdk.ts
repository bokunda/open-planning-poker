import type { ThemeMode } from './theme.service';

/**
 * The Microsoft Teams JavaScript client (TeamsJS), loaded from Microsoft's CDN only on pages that run inside
 * Teams: the tab's configuration page and the game in the tab (`?embed=teams`). OPP-23.
 */

type SdkCallback<T> = (error: { errorCode: number; message?: string } | null, result: T | null) => void;

/** The parts of TeamsJS the app uses. */
export interface TeamsSdk {
  app: {
    initialize(): Promise<void>;
    notifySuccess(): void;
    getContext(): Promise<TeamsContext>;
    registerOnThemeChangeHandler(handler: (theme: string) => void): void;
  };
  pages: {
    config: {
      setValidityState(valid: boolean): void;
      registerOnSaveHandler(handler: (save: { notifySuccess(): void; notifyFailure(reason?: string): void }) => void): void;
      setConfig(config: { entityId: string; contentUrl: string; websiteUrl: string; suggestedDisplayName: string }): Promise<void>;
    };
  };
  meeting?: {
    getAppContentStageSharingCapabilities(callback: SdkCallback<{ doesAppHaveSharePermission: boolean }>): void;
    shareAppContentToStage(callback: SdkCallback<boolean>, appContentUrl: string): void;
  };
}

/** The parts of `app.getContext()` the app reads. */
export interface TeamsContext {
  app?: { theme?: string };
  page?: { frameContext?: string };
}

export const TEAMS_SDK_URL = 'https://res.cdn.office.net/teams-js/2.22.0/js/MicrosoftTeams.min.js';
/** Outside Teams `app.initialize()` never settles. */
export const TEAMS_INIT_TIMEOUT_MS = 5000;

let loading: Promise<TeamsSdk> | undefined;

/** Loads TeamsJS once per page. Reuses `window.microsoftTeams` when it is already there. */
export function loadTeamsSdk(doc: Document = document): Promise<TeamsSdk> {
  const present = (): TeamsSdk | undefined => (doc.defaultView as unknown as { microsoftTeams?: TeamsSdk } | null)?.microsoftTeams;
  loading ??= new Promise<TeamsSdk>((resolve, reject) => {
    const existing = present();
    if (existing) {
      resolve(existing);
      return;
    }
    const script = doc.createElement('script');
    script.src = TEAMS_SDK_URL;
    script.crossOrigin = 'anonymous';
    script.onload = () => {
      const teams = present();
      teams ? resolve(teams) : reject(new Error('Teams SDK missing'));
    };
    script.onerror = () => reject(new Error('Teams SDK failed to load'));
    doc.head.appendChild(script);
  }).catch(err => {
    loading = undefined;
    throw err;
  });
  return loading;
}

/** For tests: forget the loaded SDK. */
export function resetTeamsSdk(): void {
  loading = undefined;
}

/**
 * Initializes TeamsJS and tells Teams the page has loaded. Rejects when Teams does not answer within `timeoutMs`,
 * which is what happens outside Teams.
 */
export async function initializeTeams(teams: TeamsSdk, timeoutMs = TEAMS_INIT_TIMEOUT_MS): Promise<TeamsSdk> {
  let timer: ReturnType<typeof setTimeout> | undefined;
  try {
    await Promise.race([
      teams.app.initialize(),
      new Promise<never>((_, reject) => timer = setTimeout(() => reject(new Error('not in Teams')), timeoutMs)),
    ]);
  } finally {
    clearTimeout(timer);
  }
  teams.app.notifySuccess();
  return teams;
}

/** Loads and initializes TeamsJS. Browser only; only call it in a frame. */
export async function connectTeams(timeoutMs = TEAMS_INIT_TIMEOUT_MS): Promise<TeamsSdk> {
  return initializeTeams(await loadTeamsSdk(), timeoutMs);
}

/** Teams themes are `default`, `dark` and `contrast`; the app has light and dark. */
export function themeFromTeams(theme: string | undefined): ThemeMode {
  return theme === 'dark' || theme === 'contrast' ? 'dark' : 'light';
}

/** Applies the Teams theme now and whenever the user changes it in Teams. */
export async function followTeamsTheme(teams: TeamsSdk, apply: (mode: ThemeMode) => void): Promise<TeamsContext> {
  const context = await teams.app.getContext();
  apply(themeFromTeams(context.app?.theme));
  teams.app.registerOnThemeChangeHandler(theme => apply(themeFromTeams(theme)));
  return context;
}

/** True in the side panel of a meeting, the only place a tab can share to the stage from. */
export function isMeetingSidePanel(context: TeamsContext): boolean {
  return context.page?.frameContext === 'sidePanel';
}

/**
 * True when Teams lets this user share the app to the meeting stage: the package declares the stage RSC
 * permission and the user is a presenter or organizer. Errors mean no.
 */
export function canShareToStage(teams: TeamsSdk): Promise<boolean> {
  const meeting = teams.meeting;
  if (!meeting) return Promise.resolve(false);
  return new Promise(resolve => {
    try {
      meeting.getAppContentStageSharingCapabilities((error, result) => resolve(!error && !!result?.doesAppHaveSharePermission));
    } catch {
      resolve(false);
    }
  });
}

/** Shares `url` (a page on a domain in the manifest's validDomains) to the meeting stage. */
export function shareToStage(teams: TeamsSdk, url: string): Promise<void> {
  const meeting = teams.meeting;
  if (!meeting) return Promise.reject(new Error('No meeting API'));
  return new Promise((resolve, reject) => {
    meeting.shareAppContentToStage((error, result) => {
      error || !result ? reject(new Error(error?.message ?? `Share to stage failed (${error?.errorCode ?? 'no result'})`)) : resolve();
    }, url);
  });
}
