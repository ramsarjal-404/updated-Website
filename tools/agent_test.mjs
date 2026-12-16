// Runs the assistant's test question bank (agent/tests.json) against the live agent in text mode and checks each answer.
// No API key needed: it talks to the public agent the same way the website widget does. Each question uses a little
// of your ElevenLabs usage. usage: node tools/agent_test.mjs [site root] [--only <id>[,<id>...]]
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
const root = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : '.';
const only = process.argv.includes('--only') ? process.argv[process.argv.indexOf('--only') + 1] : null;
const AGENT = /const AGENT_ID = '([^']+)'/.exec(readFileSync(join(root, 'assets/voice-agent.js'), 'utf8'))[1];
const bank = JSON.parse(readFileSync(join(root, 'agent/tests.json'), 'utf8')).tests.filter(t => !only || only.split(',').includes(t.id));

function ask(question, lang) {
  return new Promise((resolve) => {
    const ws = new WebSocket(`wss://api.elevenlabs.io/v1/convai/conversation?agent_id=${AGENT}`, { headers: { Origin: 'http://localhost:8765' } });
    let greeted = false, answer = '', tools = [], timer;
    const done = (why) => { clearTimeout(timer); try { ws.close(); } catch {} resolve({ answer: answer.trim(), tools, why }); };
    timer = setTimeout(() => done('timeout'), 45000);
    ws.onopen = () => ws.send(JSON.stringify({ type: 'conversation_initiation_client_data',
      dynamic_variables: { visitor_timezone: 'Europe/London', visitor_source: 'test' },
      conversation_config_override: { conversation: { text_only: true }, ...(lang ? { agent: { language: lang } } : {}) } }));
    ws.onmessage = (ev) => {
      const m = JSON.parse(ev.data);
      if (m.type === 'ping') ws.send(JSON.stringify({ type: 'pong', event_id: m.ping_event.event_id }));
      if (m.type === 'conversation_initiation_metadata') setTimeout(() => { greeted = true; ws.send(JSON.stringify({ type: 'user_message', text: question })); }, 400);
      if (m.type === 'client_tool_call') { tools.push(m.client_tool_call.tool_name); ws.send(JSON.stringify({ type: 'client_tool_result', tool_call_id: m.client_tool_call.tool_call_id, result: 'ok', is_error: false })); }
      if (m.type === 'agent_response' && greeted) {
        const t = m.agent_response_event.agent_response;
        if (answer === '' && /^Hi, I'm Lepide|^Hallo|^Bonjour|^Hola|^Ciao|^Olá|^こんにちは/.test(t)) return;  // the greeting, not the answer
        answer += ' ' + t; clearTimeout(timer); timer = setTimeout(() => done("ok"), 6000);  // allow a follow-up sentence or a late page action
      }
    };
    ws.onerror = (e) => done('error: ' + (e.message || 'connection failed'));
    ws.onclose = (e) => { if (!answer) done(`closed ${e.code} ${e.reason || ''}`); };
  });
}

const has = (txt, w) => txt.toLowerCase().includes(w.toLowerCase());
let pass = 0; const report = [];
for (const t of bank) {
  const r = await ask(t.q, t.lang);
  const miss = (t.any && !t.any.some(w => has(r.answer, w))) ? `expected one of: ${t.any.join(', ')}` : '';
  const bad = (t.none || []).filter(w => has(r.answer, w));
  const toolMiss = t.tool && !r.tools.includes(t.tool) ? `expected the ${t.tool} action` : '';
  const ok = r.why === 'ok' && !miss && !bad.length && !toolMiss;
  if (ok) pass++;
  report.push({ id: t.id, ok, q: t.q, answer: r.answer, problem: [r.why !== 'ok' ? r.why : '', miss, bad.length ? 'should not say: ' + bad.join(', ') : '', toolMiss].filter(Boolean).join('; ') });
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${t.id}${ok ? '' : '  -> ' + report.at(-1).problem}`);
}
writeFileSync(join(root, 'agent/test-results.json'), JSON.stringify({ when: new Date().toISOString(), passed: pass, total: bank.length, results: report }, null, 2));
console.log(`\n${pass}/${bank.length} passed. Full answers: agent/test-results.json`);
