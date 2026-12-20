/**
 * Kubeerra Market Brief: the 7:00 AM sender (D-070).
 *
 * Runs in the Kubeerra Google account (kubeerra@dhariwalsecurities.com), never in Claude. Every
 * morning at about 7:00 AM IST it reads deliverables/send/latest.json from the brief's GitHub
 * repository. When that issue is dated today and marked ready (its checks passed and its review
 * log exists), it emails it to every contact under the Google Contacts label
 * "Kubeerra Market Brief": one message per person, addressed to that person alone, with the
 * Gmail summary as the body, the logo inline and the full PDF attached. Then it tells Shriansh
 * what it did. It sends nothing when the issue is not ready, when its files do not match the
 * manifest, or when Shriansh has emailed HOLD; it tells him instead.
 *
 * One-time setup and day-to-day use: docs/SENDING_GUIDE.md, "Automatic sending".
 * Script Properties: GITHUB_TOKEN (required, read-only access to the repository), ALERT_EMAIL
 * (where reports go; default shrianshjena@dhariwalsecurities.com), HOLD_FROM (optional, comma-
 * separated addresses allowed to send HOLD; default ALERT_EMAIL).
 */

const CONFIG = {
  repo: 'shrianshjena/Dhariwal-Daily-Capital-Markets-Report',
  branch: 'main',
  manifestPath: 'deliverables/send/latest.json',
  contactLabel: 'Kubeerra Market Brief',
  timeZone: 'Asia/Kolkata',
  sendTime: '07:00:00',
  senderName: 'Kubeerra',
  defaultAlert: 'shrianshjena@dhariwalsecurities.com',
  holdLookbackHours: 6,          // a HOLD counts from 6 hours before the issue was staged
  maxRunMs: 4.5 * 60 * 1000,     // stop inside Apps Script's 6-minute limit and continue a minute later
};

/* ---------- entry points ---------- */

/** Run once after pasting the code: checks access, then installs the daily trigger. */
function setup() {
  const manifest = githubJson_(CONFIG.manifestPath);
  const r = recipients_();
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  // fires between about 6:25 and 6:55 (Apps Script allows plus or minus 15 minutes) and then
  // schedules the send for 7:00 exactly
  ScriptApp.newTrigger('scheduleSend').timeBased().atHour(6).nearMinute(40).everyDays(1)
    .inTimezone(CONFIG.timeZone).create();
  notify_('set up', [
    'The daily send is installed: about 7:00 AM IST on the date each staged issue is for.',
    'Repository: ' + CONFIG.repo + ' (latest staged issue: ' + manifest.edition_date + ', ready: ' + manifest.ready + ').',
    'Contact label "' + r.label + '": ' + r.all + ' address(es); ' + r.list.length + ' would receive the brief.',
    r.excluded.length ? 'Excluded after an unsubscribe reply: ' + r.excluded.join(', ') : 'No unsubscribe replies found.',
    '',
    'Next: run testSendToMe to get the latest staged issue yourself.',
  ]);
}

/** The daily trigger: schedules sendBrief for 7:00 today, or sends now if 7:00 has passed. */
function scheduleSend() {
  deleteTriggers_('sendBrief');
  const seven = new Date(todayIst_() + 'T' + CONFIG.sendTime + '+05:30');
  if (new Date() >= seven) {
    runSend_(false);
  } else {
    ScriptApp.newTrigger('sendBrief').timeBased().at(seven).create();
  }
}

function sendBrief() { runSend_(false); }
function continueSend() { runSend_(true); }

/** Sends the latest staged issue to ALERT_EMAIL only, whatever its date, marked [Test]. */
function testSendToMe() {
  const manifest = githubJson_(CONFIG.manifestPath);
  const f = files_(manifest);
  GmailApp.sendEmail(alertEmail_(), '[Test] ' + manifest.subject, f.text, message_(f));
  Logger.log('Test sent to ' + alertEmail_() + ': ' + manifest.subject);
}

/** Emails ALERT_EMAIL what a send would do right now, without sending to anyone else. */
function dryRun() {
  const manifest = githubJson_(CONFIG.manifestPath);
  const today = todayIst_();
  const r = recipients_();
  const hold = findHold_(manifest);
  notify_('dry run', [
    'Today (IST): ' + today + '. Latest staged issue: ' + manifest.edition_date + ' (' + (manifest.label || '') + ').',
    'Ready: ' + manifest.ready + (manifest.ready ? '' : ' (' + manifest.not_ready_reason + ')'),
    'HOLD found: ' + (hold ? 'yes, "' + hold.getSubject() + '" from ' + hold.getFrom() : 'no'),
    'Would send today: ' + (manifest.edition_date === today && manifest.ready && !hold ? 'yes' : 'no'),
    'Contact label "' + r.label + '": ' + r.all + ' address(es); ' + r.list.length + ' would receive it.',
    r.excluded.length ? 'Excluded after an unsubscribe reply: ' + r.excluded.join(', ') : 'No unsubscribe replies found.',
  ]);
}

/** Sends today's staged issue now, after a HOLD or a failure has been resolved. Run it by hand. */
function sendTodayNow() {
  const today = todayIst_();
  const state = JSON.parse(props_().getProperty('STATE_' + today) || '{}');
  if (state.status === 'sent') throw new Error('Today\'s issue was already sent.');
  if (state.status !== 'sending' && state.status !== 'quota') props_().deleteProperty('STATE_' + today);
  props_().setProperty('IGNORE_HOLD_' + today, '1');
  runSend_(false);
}

/** Removes every trigger of this project (stops all sending). */
function removeTriggers() {
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
}

/* ---------- the send ---------- */

function runSend_(isContinuation) {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(30 * 1000)) return;            // another run is already sending
  try {
    deleteTriggers_(isContinuation ? 'continueSend' : 'sendBrief');
    const today = todayIst_();
    const manifest = githubJson_(CONFIG.manifestPath);
    const edition = manifest.edition_date;
    if (edition > today) return;                    // a weekend or holiday before the next issue
    if (edition < today) {
      if (isWeekday_(today)) {
        notify_('no brief today', ['No issue is staged for ' + today + '. The latest staged issue is for ' +
          edition + '. If today is a trading day, the evening run did not finish: check the run, then send ' +
          'the Gmail file with the PDF by hand if needed.']);
      }
      return;
    }
    const key = 'STATE_' + edition;
    const state = JSON.parse(props_().getProperty(key) || '{}');
    if (state.status === 'sent' || state.status === 'held' || state.status === 'not ready') return;
    if (!manifest.ready) {
      saveState_(key, { status: 'not ready' });
      notify_('not sent today', ['Today\'s issue (' + (manifest.label || edition) + ') was not marked ready, so ' +
        'nothing went to clients. Reason: ' + manifest.not_ready_reason]);
      return;
    }
    if (!state.status && !props_().getProperty('IGNORE_HOLD_' + today)) {
      const hold = findHold_(manifest);
      if (hold) {
        saveState_(key, { status: 'held' });
        notify_('held, not sent', ['Your HOLD email ("' + hold.getSubject() + '", ' + hold.getDate() + ') stopped ' +
          'today\'s send of ' + (manifest.label || edition) + '. Nothing went to clients.']);
        return;
      }
    }
    const f = files_(manifest);                      // checked against the manifest's SHA-256
    const r = recipients_();
    let next = state.next || 0;
    let sent = state.sent || 0;
    const failed = state.failed || [];
    const started = Date.now();
    let room = MailApp.getRemainingDailyQuota() - 2;  // keep two for the reports to Shriansh
    for (; next < r.list.length; next++) {
      if (room <= 0) {
        saveState_(key, { status: 'quota', next: next, sent: sent, failed: failed });
        notify_('daily limit reached', ['Sent to ' + sent + ' of ' + r.list.length + ' before Google\'s daily ' +
          'sending limit. The rest were not sent: ' + r.list.slice(next).join(', ')]);
        return;
      }
      if (Date.now() - started > CONFIG.maxRunMs) {
        saveState_(key, { status: 'sending', next: next, sent: sent, failed: failed });
        ScriptApp.newTrigger('continueSend').timeBased().after(60 * 1000).create();
        return;
      }
      try {
        GmailApp.sendEmail(r.list[next], manifest.subject, f.text, message_(f));
        sent++;
        room--;
      } catch (err) {
        failed.push(r.list[next] + ': ' + err.message);
      }
    }
    saveState_(key, { status: 'sent', next: next, sent: sent, failed: failed, finished: new Date().toISOString() });
    notify_('sent to ' + sent + ' client' + (sent === 1 ? '' : 's'), [
      'Subject: ' + manifest.subject,
      'Issue: ' + (manifest.label || edition) + ', staged ' + manifest.staged_at + '.',
      'Contact label "' + r.label + '": ' + r.all + ' address(es); sent to ' + sent + '.',
      failed.length ? 'Failed: ' + failed.join('; ') : 'No failures.',
      r.excluded.length ? 'Not sent after an unsubscribe reply (remove them from the label): ' + r.excluded.join(', ') : '',
    ]);
  } catch (err) {
    notify_('the morning send failed', ['Nothing more was sent after this error:', String((err && err.stack) || err)]);
    throw err;
  } finally {
    lock.releaseLock();
  }
}

function message_(f) {
  return { htmlBody: f.html, attachments: [f.pdf], inlineImages: { logo: f.logo }, name: CONFIG.senderName };
}

/* ---------- the staged files (GitHub) ---------- */

function files_(manifest) {
  const get = function (key) {
    const blob = githubBlob_(manifest.files[key]);
    const digest = sha256Hex_(blob.getBytes());
    if (digest !== manifest.sha256[key]) {
      throw new Error(manifest.files[key] + ' does not match the manifest (SHA-256 ' + digest + ')');
    }
    return blob;
  };
  const pdf = get('pdf').setName(manifest.pdf_name).setContentType('application/pdf');
  const logo = get('logo_png').setName('kubeerra-logo.png').setContentType('image/png');
  return {
    html: get('body_html').getDataAsString('UTF-8'),
    text: get('body_txt').getDataAsString('UTF-8'),
    pdf: pdf,
    logo: logo,
  };
}

function githubBlob_(path) {
  const token = props_().getProperty('GITHUB_TOKEN');
  if (!token) throw new Error('GITHUB_TOKEN is missing: add it under Project Settings > Script Properties.');
  const url = 'https://api.github.com/repos/' + CONFIG.repo + '/contents/' + path + '?ref=' + CONFIG.branch;
  const res = UrlFetchApp.fetch(url, {
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github.raw+json',
               'X-GitHub-Api-Version': '2022-11-28' },
    muteHttpExceptions: true,
  });
  const code = res.getResponseCode();
  if (code !== 200) {
    throw new Error('GitHub answered ' + code + ' for ' + path +
      (code === 401 || code === 403 ? ' (the token may have expired or lost access)' : ''));
  }
  return res.getBlob();
}

function githubJson_(path) {
  return JSON.parse(githubBlob_(path).getDataAsString('UTF-8'));
}

function sha256Hex_(bytes) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, bytes)
    .map(function (b) { return ('0' + (b & 0xff).toString(16)).slice(-2); }).join('');
}

/* ---------- recipients (Google Contacts label) ---------- */

function recipients_() {
  const group = contactGroup_();
  const emails = labelEmails_(group);
  const unsub = unsubscribed_();
  return {
    label: group.formattedName || group.name,
    all: emails.length,
    excluded: emails.filter(function (e) { return unsub[e]; }),
    list: emails.filter(function (e) { return !unsub[e]; }).sort(),
  };
}

function contactGroup_() {
  const want = CONFIG.contactLabel.trim().toLowerCase();
  let token = null;
  do {
    const res = People.ContactGroups.list({ pageSize: 1000, pageToken: token, groupFields: 'name,memberCount' });
    const match = (res.contactGroups || []).filter(function (g) {
      return ((g.formattedName || g.name || '').trim().toLowerCase() === want);
    })[0];
    if (match) return match;
    token = res.nextPageToken;
  } while (token);
  throw new Error('No Google Contacts label named "' + CONFIG.contactLabel + '" in ' + me_());
}

function labelEmails_(group) {
  const full = People.ContactGroups.get(group.resourceName, { maxMembers: 10000 });
  const members = full.memberResourceNames || [];
  const seen = {};
  const out = [];
  for (let i = 0; i < members.length; i += 200) {
    const batch = People.People.getBatchGet({ resourceNames: members.slice(i, i + 200), personFields: 'emailAddresses' });
    (batch.responses || []).forEach(function (r) {
      const list = (r.person && r.person.emailAddresses) || [];
      const primary = list.filter(function (e) { return e.metadata && e.metadata.primary; })[0] || list[0];
      const email = primary && primary.value ? primary.value.trim().toLowerCase() : '';
      if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && !seen[email]) {
        seen[email] = true;
        out.push(email);
      }
    });
  }
  return out;
}

/** Addresses that replied "Unsubscribe" to this mailbox: the subject, or a short first line. */
function unsubscribed_() {
  const out = {};
  const mine = me_();
  GmailApp.search('unsubscribe -from:me', 0, 100).forEach(function (t) {
    t.getMessages().forEach(function (m) {
      const from = address_(m.getFrom());
      if (!from || from === mine) return;
      const first = (m.getPlainBody() || '').split('\n').map(function (l) { return l.trim(); })
        .filter(function (l) { return l; })[0] || '';
      if (/unsubscribe/i.test(m.getSubject()) || (first.length < 80 && /\bunsubscribe\b/i.test(first))) out[from] = true;
    });
  });
  return out;
}

/* ---------- HOLD ---------- */

function findHold_(manifest) {
  const allowed = holdSenders_();
  const since = new Date(new Date(manifest.staged_at).getTime() - CONFIG.holdLookbackHours * 3600 * 1000);
  const threads = GmailApp.search('subject:hold newer_than:4d', 0, 20);
  for (let i = 0; i < threads.length; i++) {
    const msgs = threads[i].getMessages();
    for (let j = 0; j < msgs.length; j++) {
      const m = msgs[j];
      if (allowed.indexOf(address_(m.getFrom())) !== -1 && /^\s*hold\b/i.test(m.getSubject()) && m.getDate() >= since) {
        return m;
      }
    }
  }
  return null;
}

function holdSenders_() {
  const raw = props_().getProperty('HOLD_FROM') || alertEmail_();
  return raw.split(',').map(function (s) { return s.trim().toLowerCase(); }).filter(function (s) { return s; });
}

/* ---------- small helpers ---------- */

function notify_(title, lines) {
  GmailApp.sendEmail(alertEmail_(), 'Kubeerra Market Brief sender: ' + title,
    lines.filter(function (l) { return l !== null && l !== undefined; }).join('\n'), { name: CONFIG.senderName });
}

function props_() { return PropertiesService.getScriptProperties(); }
function alertEmail_() { return (props_().getProperty('ALERT_EMAIL') || CONFIG.defaultAlert).trim(); }
function me_() { return Session.getEffectiveUser().getEmail().toLowerCase(); }
function saveState_(key, value) { props_().setProperty(key, JSON.stringify(value)); }

function address_(from) {
  const m = String(from || '').match(/<([^>]+)>/);
  return (m ? m[1] : String(from || '')).trim().toLowerCase();
}

function todayIst_() { return Utilities.formatDate(new Date(), CONFIG.timeZone, 'yyyy-MM-dd'); }

function isWeekday_(isoDate) {
  const day = Number(Utilities.formatDate(new Date(isoDate + 'T12:00:00+05:30'), CONFIG.timeZone, 'u'));
  return day >= 1 && day <= 5;                      // 1 is Monday, 7 is Sunday
}

function deleteTriggers_(handler) {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === handler) ScriptApp.deleteTrigger(t);
  });
}
