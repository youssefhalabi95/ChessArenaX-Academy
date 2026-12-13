(function () {
  const meta = document.querySelector('meta[name="csrf-token"]');
  const token = meta ? meta.content : '';
  const moduleForPath = () => {
    const p = window.location.pathname;
    if (p.startsWith('/opening')) return 'openings';
    if (p.startsWith('/tactics')) return 'tactics';
    if (p.startsWith('/endgame')) return 'endgames';
    return 'academy';
  };
  window.trackLearningEvent = async function (eventType, details = {}) {
    try {
      const response = await fetch('/api/learning/event', {
        method: 'POST',
        headers: {'Content-Type':'application/json', 'X-CSRF-Token':token},
        body: JSON.stringify({module:details.module || moduleForPath(), event_type:eventType,
          item_id:details.item_id || '', concept:details.concept || '', outcome:details.outcome || ''})
      });
      return response.ok;
    } catch (_) { return false; }
  };
  const module = moduleForPath();
  if (['openings','tactics','endgames'].includes(module)) {
    window.trackLearningEvent('module_visit', {module});
  }
})();
