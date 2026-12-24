const KEY = 'change-me-to-a-long-passphrase';
const BACKUP = 'dashboard_backup.json', HEALTH = 'dashboard_health.json';
// appsscript.json limits this script to files it created itself, so it can't open anything else in your Drive.
function find_(name) { return (Drive.Files.list({ q: `name = '${name}' and trashed = false`, orderBy: 'createdTime', fields: 'files(id)' }).files || [])[0]; }
function read_(name) {
  const file = find_(name), headers = { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() };
  return file ? JSON.parse(UrlFetchApp.fetch(`https://www.googleapis.com/drive/v3/files/${file.id}?alt=media`, { headers }).getContentText('UTF-8') || 'null') : null;
}
function write_(name, data) {
  const file = find_(name), blob = Utilities.newBlob(JSON.stringify(data), 'application/json', name);
  if (file) Drive.Files.update({}, file.id, blob); else Drive.Files.create({ name, mimeType: 'application/json' }, blob);
}
function reply_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function doGet(e) {
  if (e.parameter.key !== KEY) return reply_({ ok: false, error: 'Wrong access key' });
  if (e.parameter.what !== 'health') return reply_({ ok: true, data: read_(BACKUP) });
  return reply_({ ok: true, batches: (read_(HEALTH) || []).filter(b => b.at > Number(e.parameter.since || 0)) });
}
function doPost(e) {
  const body = JSON.parse(e.postData.contents), lock = LockService.getScriptLock();
  if (body.key !== KEY) return reply_({ ok: false, error: 'Wrong access key' });
  lock.waitLock(20000);
  try {
    if (body.what !== 'health') write_(BACKUP, body.data);
    else write_(HEALTH, (read_(HEALTH) || []).concat({ ...body, key: undefined, at: Date.now() }).slice(-120));
  } finally { lock.releaseLock(); }
  return reply_({ ok: true });
}
