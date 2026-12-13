// shared bits for search engines: the canonical origin, the name people search for, and the profile links
import { contact } from './data/about';
import { projects } from './data/projects';

export const SITE = 'https://www.darsh.app';
export const NAME = 'Darsh Gupta';
export const PHOTO = '/img/me/darsh.jpg';

export const sameAs = [...contact.links.map((l) => l.url), 'https://x.com/darshdoesbuilds'];

// every page Google should know about, for sitemap.xml
export const pages = ['/', '/projects', '/events', '/about', ...projects.flatMap((p) => (p.page ? [p.page] : []))];

// <script type="application/ld+json"> for {@html}; "<" is escaped so the JSON can never close the tag
export const jsonLd = (data: unknown) =>
	`<script type="application/ld+json">${JSON.stringify(data).replace(/</g, '\\u003c')}</script>`;
