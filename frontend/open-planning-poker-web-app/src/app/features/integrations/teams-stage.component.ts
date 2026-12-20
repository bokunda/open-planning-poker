import { ChangeDetectionStrategy, Component, Input, OnInit, PLATFORM_ID, inject, signal } from '@angular/core';
import { isPlatformBrowser } from '@angular/common';
import { MatButtonModule } from '@angular/material/button';
import { TranslocoPipe } from '@jsverse/transloco';
import { EMBED_TEAMS } from '../../shared/embed';
import { TeamsSdk, canShareToStage, connectTeams, followTeamsTheme, isMeetingSidePanel, shareToStage } from '../../shared/teams-sdk';
import { ThemeService } from '../../shared/theme.service';

/**
 * The game inside the Microsoft Teams tab (`?embed=teams`, OPP-23): connects to Teams, follows the Teams theme and,
 * in the side panel of a meeting, offers "Share to stage" when Teams allows this user to share.
 * Renders nothing outside Teams.
 */
@Component({
  selector: 'app-teams-stage',
  standalone: true,
  imports: [MatButtonModule, TranslocoPipe],
  template: `
    @if (canShare()) {
      <div class="teams-stage">
        <button mat-flat-button type="button" (click)="share()" [disabled]="sharing()">
          {{ 'teamsTab.shareToStage' | transloco }}
        </button>
        @if (failed()) {
          <span role="alert" class="error">{{ 'teamsTab.shareFailed' | transloco }}</span>
        }
      </div>
    }
  `,
  changeDetection: ChangeDetectionStrategy.OnPush,
  styles: [`
    .teams-stage { display: flex; flex-wrap: wrap; align-items: center; gap: var(--opp-space-2); padding: var(--opp-space-2) var(--opp-space-3) 0; }
    .error { color: var(--opp-danger, #d13438); font-size: .875rem; }
  `]
})
export class TeamsStageComponent implements OnInit {
  @Input({ required: true }) gameId!: string;

  private readonly theme = inject(ThemeService);
  private readonly isBrowser = isPlatformBrowser(inject(PLATFORM_ID));
  private teams?: TeamsSdk;

  readonly canShare = signal(false);
  readonly sharing = signal(false);
  readonly failed = signal(false);

  ngOnInit(): void {
    // Teams always opens the tab in a frame; a plain browser tab with ?embed=teams does not load the SDK.
    if (!this.isBrowser || window.parent === window) return;
    this.start().catch(() => undefined);
  }

  private async start(): Promise<void> {
    const teams = await connectTeams();
    this.teams = teams;
    const context = await followTeamsTheme(teams, mode => this.theme.set(mode, false));
    if (isMeetingSidePanel(context) && await canShareToStage(teams)) this.canShare.set(true);
  }

  /** The game, not the current ticket: everyone on the stage follows the host from there. */
  get stageUrl(): string {
    return `${window.location.origin}/game/${encodeURIComponent(this.gameId)}?embed=${EMBED_TEAMS}`;
  }

  async share(): Promise<void> {
    if (!this.teams) return;
    this.sharing.set(true);
    this.failed.set(false);
    try {
      await shareToStage(this.teams, this.stageUrl);
    } catch {
      this.failed.set(true);
    } finally {
      this.sharing.set(false);
    }
  }
}
