import { Apollo } from 'apollo-angular';
import { Component, inject, OnInit, afterNextRender, PLATFORM_ID, ChangeDetectionStrategy } from '@angular/core';
import { DOCUMENT, isPlatformBrowser } from '@angular/common';
import { Title, Meta } from '@angular/platform-browser';
import { ActivatedRoute } from '@angular/router';
import { Mutation, Query, RegisterUserInput, User } from '../../graphql/graphql-gateway.service';
import { GET_USER } from './user/gql/getUser.graphql';
import { REGISTER_USER } from './user/gql/registerUser.graphql';
import { BreadcrumbItem } from './game/breadcrumb/breadcrumb.component';
import { HeaderComponent } from './header/header.component';
import { BreadcrumbComponent } from './game/breadcrumb/breadcrumb.component';
import { GameComponent } from './game/game.component';
import { FooterComponent } from './footer/footer.component';
import { TeamComponent } from './team/team.component';
import { RetroComponent } from './retro/retro.component';
import { OrgComponent } from './org/org.component';
import { TranslocoService } from '@jsverse/transloco';
import { isEmbedded } from '../../shared/embed';
import { TeamsStageComponent } from '../integrations/teams-stage.component';
import { rememberRef } from '../../shared/site-ref';

@Component({
  selector: 'app-home',
  templateUrl: './home.component.html',
  styleUrl: './home.component.scss',
  standalone: true,
  changeDetection: ChangeDetectionStrategy.Eager,
  imports: [HeaderComponent, BreadcrumbComponent, GameComponent, TeamComponent, RetroComponent, OrgComponent, FooterComponent, TeamsStageComponent]
})
export class HomeComponent implements OnInit {

  username: string = '';
  userId: string = '';
  breadcrumbItems: BreadcrumbItem[] = [];
  /** /team and /team/:teamId show the team rooms instead of the game. */
  isTeamView = false;
  /** /retro/:gameId is the retro of a team sprint (OPP-162). */
  isRetroView = false;
  /** /org and /org/:orgId are organizations (OPP-154). */
  isOrgView = false;
  /** Inside the Microsoft Teams tab: no site header, breadcrumb or footer (OPP-23). */
  embedded = false;
  /** The game of /game/:id, for the Teams tab's "Share to stage". */
  gameId: string | null = null;

  private readonly title = inject(Title);
  private readonly meta = inject(Meta);
  private readonly document = inject(DOCUMENT);
  private readonly route = inject(ActivatedRoute);
  private readonly platformId = inject(PLATFORM_ID);
  private readonly i18n = inject(TranslocoService);

  constructor(private apollo: Apollo) {
    // Delay user setup until after hydration to avoid SSR/client mismatch
    afterNextRender(() => {
      this.embedded = isEmbedded();
      this.setupUser();
    });
  }

  ngOnInit(): void {
    this.isTeamView = this.route.snapshot.data['view'] === 'team';
    this.isRetroView = this.route.snapshot.data['view'] === 'retro';
    this.isOrgView = this.route.snapshot.data['view'] === 'org';
    // A website link to a team room or a retro still counts the room it leads to (OPP-181).
    if (isPlatformBrowser(this.platformId)) rememberRef(this.route.snapshot.queryParamMap.get('ref'));
    this.updatePageMeta();
    // Titles and descriptions follow the language.
    this.i18n.langChanges$.subscribe(() => this.updatePageMeta());
    this.route.paramMap.subscribe(params => {
      if (this.isOrgView) {
        this.breadcrumbItems = [{ label: 'nav.home', url: '/' }, { label: 'nav.organizations' }];
      } else if (this.isRetroView) {
        this.breadcrumbItems = [{ label: 'nav.home', url: '/' }, { label: 'nav.teams', url: '/team' }, { label: 'nav.retro' }];
      } else if (this.isTeamView) {
        this.updateTeamBreadcrumb(params.get('teamId'));
      } else {
        this.gameId = params.get('id');
        this.updateBreadcrumb(params.get('id'), params.get('ticketId'));
      }
    });
  }

  private updateTeamBreadcrumb(teamId: string | null): void {
    this.breadcrumbItems = teamId
      ? [{ label: 'nav.home', url: '/' }, { label: 'nav.teams', url: '/team' }, { label: 'nav.teamRoom' }]
      : [{ label: 'nav.home', url: '/' }, { label: 'nav.teams' }];
  }

  private updateBreadcrumb(gameId: string | null, ticketId: string | null): void {
    const items: BreadcrumbItem[] = [
      { label: 'nav.home', url: '/' }
    ];
    if (gameId) {
      items.push({ label: 'nav.game', url: `/game/${gameId}` });
    }
    if (ticketId) {
      items.push({ label: 'nav.voting' });
    }
    this.breadcrumbItems = items;
  }

  private setCanonical(url: string): void {
    let link = this.document.querySelector<HTMLLinkElement>('link[rel="canonical"]');
    if (!link) {
      link = this.document.createElement('link');
      link.setAttribute('rel', 'canonical');
      this.document.head.appendChild(link);
    }
    link.setAttribute('href', url);
  }

  private updatePageMeta(): void {
    const baseUrl = 'https://app.openplanningpoker.com';
    const indexRobots = 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1';
    const noindexRobots = 'noindex, nofollow';

    const gameId = this.route.snapshot.paramMap.get('id') ?? this.route.snapshot.paramMap.get('gameId');
    const ticketId = this.route.snapshot.paramMap.get('ticketId');
    const teamId = this.route.snapshot.paramMap.get('teamId');
    const orgId = this.route.snapshot.paramMap.get('orgId');
    const routePath = this.route.snapshot.routeConfig?.path ?? '';

    let pageUrl = `${baseUrl}/`;
    let pageTitle = this.i18n.translate('meta.homeTitle');
    let pageDesc = this.i18n.translate('meta.homeDescription');
    let robots = indexRobots;

    if (this.isRetroView) {
      pageUrl = gameId ? `${baseUrl}/retro/${gameId}` : `${baseUrl}/team`;
      pageTitle = this.i18n.translate('meta.retroTitle');
      robots = noindexRobots;
    } else if (this.isOrgView) {
      pageUrl = orgId ? `${baseUrl}/org/${orgId}` : `${baseUrl}/org`;
      pageTitle = this.i18n.translate('meta.orgTitle');
      robots = orgId ? noindexRobots : indexRobots;
    } else if (this.isTeamView) {
      pageUrl = teamId ? `${baseUrl}/team/${teamId}` : `${baseUrl}/team`;
      pageTitle = this.i18n.translate(teamId ? 'meta.teamRoomTitle' : 'meta.teamRoomsTitle');
      robots = teamId ? noindexRobots : indexRobots;
    } else if (gameId && ticketId) {
      pageUrl = `${baseUrl}/game/${gameId}/ticket/${ticketId}`;
      pageTitle = this.i18n.translate('meta.votingTitle');
      pageDesc = this.i18n.translate('meta.votingDescription');
      robots = noindexRobots;
    } else if (gameId) {
      pageUrl = `${baseUrl}/game/${gameId}`;
      pageTitle = this.i18n.translate('meta.roomTitle');
      pageDesc = this.i18n.translate('meta.roomDescription');
      robots = noindexRobots;
    } else if (routePath === 'game') {
      pageUrl = `${baseUrl}/game`;
    }

    this.title.setTitle(pageTitle);
    this.meta.updateTag({ name: 'description', content: pageDesc });
    this.meta.updateTag({ name: 'robots', content: robots });
    this.setCanonical(pageUrl);
    this.meta.updateTag({ property: 'og:title', content: pageTitle });
    this.meta.updateTag({ property: 'og:description', content: pageDesc });
    this.meta.updateTag({ property: 'og:url', content: pageUrl });
    this.meta.updateTag({ name: 'twitter:url', content: pageUrl });
    this.meta.updateTag({ name: 'twitter:title', content: pageTitle });
    this.meta.updateTag({ name: 'twitter:description', content: pageDesc });
  }

  public userExists(): boolean {
    return this.username !== '';
  }

  private setupUser() {

    this.apollo.watchQuery<Query>({query: GET_USER})
    .valueChanges
    .subscribe({
      next: ({ data, loading }) => {
        // Apollo Client 4 first emits a loading result without data; registering then would
        // replace the user (and the token) on every page load.
        if (loading) return;
        let currentUser = data?.currentUser as User;
        if (currentUser?.userName) {
          this.username = currentUser.userName;
          this.userId = currentUser.id;
        }
        else
        {
          this.registerUser();
        }
      },
      error: ({ error }) => {
        this.registerUser();
      }
    });
  }

  private registerUser(): void {
    this.apollo.mutate<Mutation, RegisterUserInput>({
      mutation: REGISTER_USER,
      variables: {},
      refetchQueries: [{ query: GET_USER }]
    }).subscribe({
      next: ({ data }) => {
        if (data?.registerUser?.registerUserResponse?.token) {
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('token', data.registerUser.registerUserResponse.token);
          }
          this.username = data.registerUser.registerUserResponse.userName;
          this.userId = data.registerUser.registerUserResponse.id;
        }
      }
    });
  }

}
