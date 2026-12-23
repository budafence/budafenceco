// Helpers for the IndexNow plugin (index.js). After each successful deploy, tell IndexNow (Bing and other engines that use it)
// which pages changed, so they recrawl within hours. It runs after the site is live
// and can never fail or block a deploy.
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

function sitemapUrls(dir) {
  try {
    const xml = fs.readFileSync(path.join(dir, 'sitemap.xml'), 'utf8');
    return [...xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)].map(m => m[1]);
  } catch (e) { return []; }
}

function fileToUrl(file, host) {
  if (!file.endsWith('.html')) return null;
  let p = '/' + file.replace(/\.html$/, '');
  if (p.endsWith('/index')) p = p.slice(0, -'/index'.length);
  return 'https://' + host + (p === '' ? '/' : p);
}

function changedUrls({ host, from, to, all, cwd }) {
  let files;
  try {
    files = execSync(`git diff --name-only ${from} ${to}`, { cwd, encoding: 'utf8' }).split('\n').filter(Boolean);
  } catch (e) { return { urls: [], note: 'could not compare commits' }; }
  // First deploy with this plugin, or the plugin itself changed: send every page once.
  if (files.some(f => f.startsWith('plugins/indexnow/'))) return { urls: all, note: 'plugin changed, sending all pages' };
  const live = new Set(all);
  const urls = [...new Set(files.map(f => fileToUrl(f, host)).filter(u => u && live.has(u)))];
  if (files.includes('sitemap.xml')) urls.push('https://' + host + '/sitemap.xml');
  return { urls, note: `${files.length} files changed` };
}

async function submit({ host, key, urls }) {
  const body = JSON.stringify({ host, key, keyLocation: `https://${host}/${key}.txt`, urlList: urls.slice(0, 10000) });
  const res = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8' }, body,
  });
  return res.status;
}

module.exports = { changedUrls, fileToUrl, sitemapUrls, submit };
