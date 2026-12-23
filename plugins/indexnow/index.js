// After each successful deploy, tell IndexNow (Bing and other engines that use it)
// which pages changed. Netlify only allows event handlers to be exported here,
// so the helpers live in lib.js.
const { changedUrls, sitemapUrls, submit } = require('./lib.js');

module.exports = {
  onSuccess: async ({ inputs, constants, utils }) => {
    try {
      if (process.env.CONTEXT && process.env.CONTEXT !== 'production') return;
      const host = inputs.host, key = inputs.key;
      const from = process.env.CACHED_COMMIT_REF, to = process.env.COMMIT_REF;
      if (!from || !to || from === to) { console.log('IndexNow: nothing to compare, skipped'); return; }
      const all = sitemapUrls(constants.PUBLISH_DIR || '.');
      const { urls, note } = changedUrls({ host, from, to, all, cwd: process.cwd() });
      if (!urls.length) { console.log(`IndexNow: no page changes (${note})`); return; }
      const status = await submit({ host, key, urls });
      const msg = `IndexNow: sent ${urls.length} URL(s), response ${status} (${note})`;
      console.log(msg + '\n' + urls.join('\n'));
      utils.status.show({ title: 'IndexNow', summary: msg });
    } catch (e) {
      console.log('IndexNow: skipped after an error: ' + e.message);
    }
  },
};
