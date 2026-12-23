const KEY = 'change-me-to-a-long-passphrase';
const BACKUP = 'dashboard_backup.json', HEALTH = 'dashboard_health.json';
function file_(name) {
  const found = DriveApp.getFilesByName(name);
  return found.hasNext() ? found.next() : DriveApp.createFile(name, 'null', 'application/json');
}
function read_(name) { return JSON.parse(file_(name).getBlob().getDataAsString('UTF-8') || 'null'); }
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
    if (body.what !== 'health') file_(BACKUP).setContent(JSON.stringify(body.data));
    else file_(HEALTH).setContent(JSON.stringify((read_(HEALTH) || [])
      .concat({ ...body, key: undefined, at: Date.now() }).slice(-120)));
  } finally { lock.releaseLock(); }
  return reply_({ ok: true });
}
