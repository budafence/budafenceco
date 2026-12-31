import sys
src, dst = sys.argv[1], sys.argv[2]
html = open(src, encoding='utf-8').read()
orig = html
edits = []

# 1. Schema: founding year + same business ID as the homepage
edits.append(("schema foundingDate", '"foundingDate": "2015",', '"foundingDate": "2016",'))
edits.append(("schema @id matches homepage", '"@id": "https://budafenceco.com",', '"@id": "https://budafenceco.com/#organization",'))

# 2. Trust badge: false review count -> verifiable Chamber membership (same as homepage)
edits.append(("trust badge 148",
  '<div class="trust-badge-icon" aria-hidden="true">⭐</div>\n        <div class="trust-badge-text">148 Five-Star<br>Google Reviews</div>',
  '<div class="trust-badge-icon" aria-hidden="true">🤝</div>\n        <div class="trust-badge-text">Buda Chamber<br>Member</div>'))

# 3. Sidebar claims
edits.append(("sidebar 10+ years",
  '<strong>10+ Years Experience</strong> in Central Texas',
  '<strong>Serving Central Texas</strong> since 2016'))
edits.append(("sidebar 148 reviews",
  '<strong>148 Five-Star Google Reviews</strong> from satisfied customers',
  '<strong>5,000+ Fences Installed</strong> across Central Texas'))

# 4. Footer year
edits.append(("footer since 2015", 'Family-owned and operated since 2015.', 'Family-owned and operated since 2016.'))

# 5. Form: spam honeypot, email subject, lead-source question
edits.append(("form hidden fields",
  '<form action="https://formspree.io/f/xdkdgqlg" method="POST" id="estimate-form">\n',
  '<form action="https://formspree.io/f/xdkdgqlg" method="POST" id="estimate-form">\n'
  '            <input type="hidden" name="_subject" value="New estimate request — budafenceco.com">\n'
  '            <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0;">\n'))

edits.append(("lead source question",
  '            <!-- Additional Details -->\n',
  '            <!-- How They Found Us -->\n'
  '            <div class="form-group">\n'
  '              <label for="lead-source" class="form-label">How did you find us? <span style="font-weight:400;color:#9ca3af;">(optional)</span></label>\n'
  '              <select id="lead-source" name="lead_source" class="form-select">\n'
  '                <option value="">Select one</option>\n'
  '                <option value="Google search">Google search</option>\n'
  '                <option value="Google Maps / Google reviews">Google Maps / Google reviews</option>\n'
  '                <option value="AI assistant (ChatGPT, Gemini, etc.)">AI assistant (ChatGPT, Gemini, etc.)</option>\n'
  '                <option value="Facebook">Facebook</option>\n'
  '                <option value="Nextdoor">Nextdoor</option>\n'
  '                <option value="Friend, neighbor or referral">Friend, neighbor or referral</option>\n'
  '                <option value="Saw a yard sign or our truck">Saw a yard sign or our truck</option>\n'
  '                <option value="Past customer">Past customer</option>\n'
  '                <option value="Other">Other</option>\n'
  '              </select>\n'
  '            </div>\n\n'
  '            <!-- Additional Details -->\n'))

# 6. Submit button: id so the script can show "Sending..."
edits.append(("submit button id", '<button type="submit" class="form-submit">', '<button type="submit" class="form-submit" id="form-submit-btn">'))

# 7. Form script: show "Thank You" only after Formspree confirms; otherwise fall back to a normal submit
old_js = """      if (form && formContainer && formSuccess) {
        form.addEventListener('submit', function(e) {
          // Let Formspree handle the actual submission
          // After a brief delay, show success message
          setTimeout(function() {
            formContainer.style.display = 'none';
            formSuccess.style.display = 'block';
            window.scrollTo({ top: 0, behavior: 'smooth' });
          }, 1000);
        });
      }"""
new_js = """      if (form && formContainer && formSuccess && window.fetch && window.FormData) {
        var submitBtn = document.getElementById('form-submit-btn');
        var sending = false;
        form.addEventListener('submit', function(e) {
          e.preventDefault();
          if (sending) return;
          sending = true;
          if (submitBtn) { submitBtn.disabled = true; submitBtn.style.opacity = '0.7'; submitBtn.lastChild.textContent = ' Sending...'; }
          fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
            .then(function(res) {
              if (!res.ok) throw new Error('Form service returned ' + res.status);
              // Confirmed received: show the thank-you message and record the lead
              formContainer.style.display = 'none';
              formSuccess.style.display = 'block';
              formSuccess.scrollIntoView({ behavior: 'smooth', block: 'center' });
              if (typeof gtag === 'function') {
                var src = document.getElementById('lead-source');
                gtag('event', 'generate_lead', { form_name: 'estimate_request', lead_source: src && src.value ? src.value : 'not given' });
              }
            })
            .catch(function() {
              // Anything unexpected: send the form the normal way so the request is never lost
              form.submit();
            });
        });
      }

      // ===== PHONE CALL TRACKING =====
      document.querySelectorAll('a[href^="tel:"]').forEach(function(link) {
        link.addEventListener('click', function() {
          if (typeof gtag === 'function') gtag('event', 'phone_call_click', { page: 'contact' });
        });
      });"""
edits.append(("form submit script", old_js, new_js))

for label, old, new in edits:
    n = html.count(old)
    if n != 1:
        print(f"[FAIL] {label}: found {n} times"); sys.exit(1)
    html = html.replace(old, new)
    print(f"[ok]   {label}")

open(dst, 'w', encoding='utf-8').write(html)
print(f"\nwrote {dst}: {len(orig)} -> {len(html)} chars")
