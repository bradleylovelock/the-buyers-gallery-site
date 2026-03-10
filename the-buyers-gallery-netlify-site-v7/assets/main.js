document.addEventListener('DOMContentLoaded', () => {
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav');
  if (navToggle && nav) navToggle.addEventListener('click', () => nav.classList.toggle('open'));

  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => { if (entry.isIntersecting) entry.target.classList.add('visible'); });
    }, { threshold: 0.14 });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('visible'));
  }

  const counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    const counterObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = Number(el.dataset.count || 0);
        const suffix = el.dataset.suffix || '';
        const duration = 1300;
        const start = performance.now();
        const run = (now) => {
          const progress = Math.min((now - start) / duration, 1);
          const value = Math.floor(progress * target);
          el.textContent = value.toLocaleString('en-GB') + suffix;
          if (progress < 1) requestAnimationFrame(run);
        };
        requestAnimationFrame(run);
        counterObserver.unobserve(el);
      });
    }, { threshold: 0.45 });
    counters.forEach(el => counterObserver.observe(el));
  }

  const valuationForm = document.getElementById('valuationForm');
  if (valuationForm) {
    const STORAGE_KEY = 'buyersGalleryValuationDraft';
    const stepEls = valuationForm.querySelectorAll('[data-step]');
    const badges = valuationForm.querySelectorAll('.step-badge');
    let currentStep = 1;
    let partialSubmitted = false;

    const updateStep = (step) => {
      currentStep = step;
      stepEls.forEach(el => el.classList.toggle('hide', Number(el.dataset.step) !== step));
      badges.forEach(el => el.classList.toggle('active', Number(el.dataset.badge) === step));
      const indicator = valuationForm.querySelector('.step-current');
      if (indicator) indicator.textContent = String(step);
      valuationForm.scrollIntoView({ behavior:'smooth', block:'start' });
    };

    const saveDraft = () => {
      const formData = new FormData(valuationForm);
      const data = {};
      for (const [k, v] of formData.entries()) {
        if (v instanceof File) continue;
        data[k] = v;
      }
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    };

    const restoreDraft = () => {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const data = JSON.parse(raw);
        Object.entries(data).forEach(([k, v]) => {
          const field = valuationForm.elements.namedItem(k);
          if (field && !field.value) field.value = v;
        });
      } catch (e) {}
    };

    const submitHiddenForm = (formName, fields) => {
      const payload = new URLSearchParams();
      payload.append('form-name', formName);
      Object.entries(fields).forEach(([k, v]) => payload.append(k, v || ''));
      return fetch('/', {
        method: 'POST',
        headers: {'Content-Type': 'application/x-www-form-urlencoded'},
        body: payload.toString()
      });
    };

    valuationForm.querySelectorAll('input, select, textarea').forEach(field => {
      field.addEventListener('input', saveDraft);
      field.addEventListener('change', saveDraft);
    });

    valuationForm.querySelectorAll('[data-next]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const required = valuationForm.querySelectorAll(`[data-step="${currentStep}"] [required]`);
        let ok = true;
        required.forEach(field => { if (!field.reportValidity()) ok = false; });
        if (!ok) return;
        saveDraft();
        if (currentStep === 2 && !partialSubmitted) {
          try {
            await submitHiddenForm('buyers-gallery-partial-lead', {
              enquiry_type: 'Partial lead',
              registration: valuationForm.registration.value,
              mileage: valuationForm.mileage.value,
              make: valuationForm.make.value,
              model: valuationForm.model.value,
              name: valuationForm.name.value,
              mobile: valuationForm.mobile.value,
              email: valuationForm.email.value,
              postcode: valuationForm.postcode.value,
            });
            partialSubmitted = true;
          } catch (e) {
            console.warn('Partial lead capture skipped', e);
          }
        }
        if (currentStep < 3) updateStep(currentStep + 1);
      });
    });

    valuationForm.querySelectorAll('[data-back]').forEach(btn => btn.addEventListener('click', () => {
      if (currentStep > 1) updateStep(currentStep - 1);
    }));

    restoreDraft();
    updateStep(1);
    valuationForm.addEventListener('submit', () => localStorage.removeItem(STORAGE_KEY));
  }

  const blogGrid = document.getElementById('blogGrid');
  if (blogGrid) {
    fetch('assets/blog-posts.json')
      .then(r => r.json())
      .then(data => {
        const posts = (data.posts || []).slice().sort((a,b) => new Date(b.date) - new Date(a.date));
        blogGrid.innerHTML = posts.map(post => `
          <article class="card blog-card reveal">
            <img src="${post.image}" alt="${post.title}">
            <div class="content">
              <div class="blog-meta">${new Date(post.date).toLocaleDateString('en-GB', { day:'numeric', month:'long', year:'numeric' })}</div>
              <h3>${post.title}</h3>
              <p>${post.excerpt}</p>
              <div class="note" style="margin-top:14px">${post.content}</div>
            </div>
          </article>`).join('');
        document.querySelectorAll('.blog-card').forEach(el => el.classList.add('visible'));
      })
      .catch(() => {
        blogGrid.innerHTML = '<div class="card feature-card"><h3>Blog coming soon</h3><p>Connect Netlify CMS at /admin to start publishing articles with photos.</p></div>';
      });
  }
});
