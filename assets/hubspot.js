/* HubSpot: forms and chat (review, 30 Nov 2026: "use HubSpot forms" and "HubSpot's native chat").
   Off until Lepide fills in PORTAL_ID and the form IDs below; with an empty PORTAL_ID nothing loads and the site's own
   forms and assistant keep working. When it's on:
   - each form listed in FORMS is replaced by its HubSpot form in the same place (HubSpot handles fields, consent,
     validation and the CRM record), and
   - HubSpot's tracking and chat widget load, and the ElevenLabs assistant (assets/voice-agent.js) stays off.
   Find the IDs in HubSpot: Settings > Account details (Hub ID = PORTAL_ID), Marketing > Forms > form > Share/Embed. */
(() => {
  const PORTAL_ID = '';            // e.g. '1234567'
  const REGION = 'na1';            // 'eu1' for an EU-hosted HubSpot account
  const CHAT = true;               // use HubSpot chat in place of the ElevenLabs assistant
  const FORMS = {                  // our form (CSS selector) -> HubSpot form ID
    '#nlForm': '',                 // newsletter (footer of every page)
    'form.ls-form': '',            // live session registration
    '#rsForm': '',                 // gated ebooks, whitepapers and guides
    '#ftForm': '',                 // free tool downloads
    '#dmForm': '',                 // book a demo / risk assessment
    '#iaForm': '',                 // live demo access
    '#coContact': '',              // contact us
    '#coApply': '',                // become a partner
    '#coDeal': '',                 // register a deal
    '#jobForm': '',                // job applications
    '#asForm': ''                  // ROI calculator
  };
  if (!PORTAL_ID) return;
  window.lpHubSpot = { portal: PORTAL_ID, chat: CHAT };
  const load = (src, id) => new Promise((ok, fail) => {
    if (id && document.getElementById(id)) return ok();
    const s = document.createElement('script'); s.src = src; s.async = true; s.defer = true; if (id) s.id = id;
    s.onload = ok; s.onerror = fail; document.head.appendChild(s);
  });
  // tracking + chat (the chat widget comes with the tracking code when chat is switched on in HubSpot)
  if (CHAT) { load(`https://js${REGION === 'eu1' ? '-eu1' : ''}.hs-scripts.com/${PORTAL_ID}.js`, 'hs-script-loader'); document.querySelector('elevenlabs-convai')?.remove(); }
  const todo = Object.entries(FORMS).filter(([sel, id]) => id && document.querySelector(sel));
  if (!todo.length) return;
  load(`https://js${REGION === 'eu1' ? '-eu1' : ''}.hsforms.net/forms/embed/v2.js`).then(() => {
    todo.forEach(([sel, formId], n) => document.querySelectorAll(sel).forEach((form, k) => {
      const box = document.createElement('div'); box.className = 'hs-form-box'; box.id = `hsf-${n}-${k}`;
      form.after(box); form.hidden = true;
      window.hbspt.forms.create({ region: REGION, portalId: PORTAL_ID, formId, target: '#' + box.id });
    }));
  }).catch(() => { /* HubSpot unreachable: our own forms stay visible */ });
})();
