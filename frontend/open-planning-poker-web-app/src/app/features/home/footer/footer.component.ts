import { Component, inject, ChangeDetectionStrategy } from '@angular/core';

import { MatDialog } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { OPP_APP_VERSION, OPP_GITHUB_REPO_URL, OPP_SUPPORT, OPP_WEBSITE_URL } from '../../../shared/constants';
import { ThemeService } from '../../../shared/theme.service';
import { DonateClickDirective } from '../../../shared/analytics';
import { TranslocoPipe } from '@jsverse/transloco';

@Component({
  selector: 'app-footer',
  templateUrl: './footer.component.html',
  styleUrl: './footer.component.scss',
  standalone: true,
  changeDetection: ChangeDetectionStrategy.Eager,
  imports: [TranslocoPipe, MatButtonModule, MatIconModule, DonateClickDirective]
})
export class FooterComponent {
  private readonly dialog = inject(MatDialog);
  readonly themeService = inject(ThemeService);

  readonly appVersion = OPP_APP_VERSION;
  readonly githubUrl = OPP_GITHUB_REPO_URL;
  readonly websiteUrl = OPP_WEBSITE_URL;
  readonly support = OPP_SUPPORT;
  readonly currentYear = new Date().getFullYear();
  /**
   * "Powered by Bitcrafta" links to Bitcrafta's case study; the query tells Bitcrafta's analytics where the visit came from.
   * The link needs rel="noreferrer": Bitcrafta's host answers 403 to any Referer that contains "poker".
   */
  readonly bitcraftaUtm = '?utm_source=openplanningpoker&utm_medium=referral&utm_campaign=powered_by_app';

  get isDark(): boolean {
    return this.themeService.isDark;
  }

  toggleTheme(): void {
    this.themeService.toggle();
  }

  async openInfoDialog(): Promise<void> {
    const { InfoDialogComponent } = await import('../../../shared/dialogs/info/info.component');
    this.dialog.open(InfoDialogComponent, {
      maxWidth: '900px',
      enterAnimationDuration: '150ms',
      exitAnimationDuration: '150ms'
    });
  }
}
