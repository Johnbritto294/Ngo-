/* ===========================================================
   STACKLY — Core Interactions, Component Logic & GSAP Animations
   =========================================================== */

document.addEventListener('DOMContentLoaded', () => {

  if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
    gsap.registerPlugin(ScrollTrigger);
  }

  /* ---------------- Preloader ---------------- */
  const preloader = document.querySelector('.preloader');
  if (preloader) {
    if (typeof gsap !== 'undefined') {
      gsap.to(preloader, {
        opacity: 0,
        duration: 0.5,
        delay: 0.3,
        onComplete: () => preloader.style.display = 'none'
      });
    } else {
      preloader.style.display = 'none';
    }
  }

  /* ---------------- Navbar scroll state ---------------- */
  const nav = document.querySelector('.navbar-stackly');
  const onScroll = () => {
    if (!nav) return;
    if (window.scrollY > 30) nav.classList.add('is-scrolled');
    else nav.classList.remove('is-scrolled');

    document.querySelectorAll('.back-to-top').forEach(btt => {
      if (window.scrollY > 250) btt.classList.add('show');
      else btt.classList.remove('show');
    });
  };
  window.addEventListener('scroll', onScroll);
  onScroll();

  /* ---------------- Mobile menu drawer ---------------- */
  const menuToggle = document.querySelector('.navbar-toggler-custom');
  const mobileMenu = document.querySelector('.mobile-menu');
  const menuClose = document.querySelector('.mobile-menu .close-btn');

  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener('click', () => {
      mobileMenu.classList.add('open');
      document.documentElement.style.overflow = 'hidden';
    });
  }
  if (menuClose && mobileMenu) {
    menuClose.addEventListener('click', () => {
      mobileMenu.classList.remove('open');
      document.body.style.overflow = '';
    });
  }
  document.querySelectorAll('.mobile-menu-links a').forEach(a => {
    a.addEventListener('click', () => {
      if (mobileMenu) {
        mobileMenu.classList.remove('open');
        document.body.style.overflow = '';
      }
    });
  });

  /* ---------------- Back to top button ---------------- */
  document.querySelectorAll('.back-to-top, [aria-label="Back to top"]').forEach(btt => {
    btt.addEventListener('click', (e) => {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  });

  /* ---------------- GSAP Hero Entrance Animations ---------------- */
  if (typeof gsap !== 'undefined') {
    if (document.querySelector('.hero-entrance')) {
      const heroTl = gsap.timeline({ defaults: { ease: 'power3.out' } });
      heroTl
        .from('.hero-entrance .eyebrow', { y: 25, opacity: 0, scale: 0.9, duration: 0.7, ease: 'back.out(1.7)' })
        .from('.hero-entrance h1', { y: 45, opacity: 0, duration: 0.9, ease: 'power4.out' }, '-=0.4')
        .from('.hero-entrance .italic-accent', { opacity: 0, scale: 1.08, duration: 0.8, ease: 'power2.out' }, '-=0.5')
        .from('.hero-entrance .lead', { y: 30, opacity: 0, duration: 0.8, ease: 'power3.out' }, '-=0.6')
        .from('.hero-entrance .hero-cta', { y: 25, opacity: 0, scale: 0.95, duration: 0.65, stagger: 0.14, ease: 'back.out(1.4)' }, '-=0.4')
        .from('.hero-stat-strip .hero-stat', { y: 25, opacity: 0, duration: 0.6, stagger: 0.12 }, '-=0.3')
        .from('.hero-rings', { opacity: 0, scale: 0.8, duration: 1.2 }, '-=0.9');

      // Continuous slow rotation of the hero growth ring motif
      gsap.to('.hero-rings svg', { rotation: 360, duration: 120, repeat: -1, ease: 'none', transformOrigin: 'center center' });
    }

    if (document.querySelector('.page-hero-entrance')) {
      gsap.from('.page-hero-entrance .breadcrumb-custom', { y: 15, opacity: 0, duration: 0.5 });
      gsap.from('.page-hero-entrance h1', { y: 35, opacity: 0, duration: 0.7, delay: 0.1 });
      gsap.from('.page-hero-entrance .lead', { y: 20, opacity: 0, duration: 0.6, delay: 0.25 });
      gsap.to('.page-hero .hero-rings svg', { rotation: 360, duration: 120, repeat: -1, ease: 'none', transformOrigin: 'center center' });
    }

    /* Scroll Reveals */
    gsap.utils.toArray('.reveal-up').forEach((el) => {
      gsap.to(el, {
        opacity: 1, y: 0, duration: 0.8, ease: 'power3.out',
        scrollTrigger: { trigger: el, start: 'top 88%' }
      });
    });

    gsap.utils.toArray('.reveal').forEach((el) => {
      gsap.to(el, {
        opacity: 1, duration: 0.9, ease: 'power2.out',
        scrollTrigger: { trigger: el, start: 'top 90%' }
      });
    });

    gsap.utils.toArray('[data-stagger]').forEach((group) => {
      const items = group.querySelectorAll('[data-stagger-item]');
      gsap.from(items, {
        y: 35, opacity: 0, duration: 0.75, ease: 'power3.out', stagger: 0.12,
        scrollTrigger: { trigger: group, start: 'top 85%' }
      });
    });

    /* Counter Animation */
    gsap.utils.toArray('[data-counter]').forEach((el) => {
      const target = parseFloat(el.getAttribute('data-counter'));
      const valStr = el.getAttribute('data-counter');
      const decimals = (valStr.includes('.') ? valStr.split('.')[1] : '').length;
      const counterObj = { val: 0 };
      ScrollTrigger.create({
        trigger: el,
        start: 'top 90%',
        once: true,
        onEnter: () => {
          gsap.to(counterObj, {
            val: target,
            duration: 2,
            ease: 'power2.out',
            onUpdate: () => {
              el.textContent = counterObj.val.toLocaleString(undefined, {
                minimumFractionDigits: decimals,
                maximumFractionDigits: decimals
              });
            }
          });
        }
      });
    });

    /* Animated Progress Rings */
    document.querySelectorAll('.ring-progress').forEach((svg) => {
      const circle = svg.querySelector('circle.value');
      if (!circle) return;
      const radius = circle.r.baseVal.value;
      const circumference = 2 * Math.PI * radius;
      const pct = parseFloat(svg.getAttribute('data-pct') || '0');
      circle.style.strokeDasharray = `${circumference} ${circumference}`;
      circle.style.strokeDashoffset = circumference;
      ScrollTrigger.create({
        trigger: svg,
        start: 'top 90%',
        once: true,
        onEnter: () => {
          gsap.to(circle, {
            strokeDashoffset: circumference - (pct / 100) * circumference,
            duration: 1.6,
            ease: 'power2.out'
          });
        }
      });
    });

    /* Progress Fill Bars */
    gsap.utils.toArray('.progress-fill').forEach((el) => {
      const pct = el.getAttribute('data-width') || '0%';
      ScrollTrigger.create({
        trigger: el,
        start: 'top 92%',
        once: true,
        onEnter: () => gsap.to(el, { width: pct, duration: 1.4, ease: 'power2.out' })
      });
    });

    /* Continuous Marquee Track */
    gsap.utils.toArray('.marquee-track').forEach((track) => {
      const w = track.scrollWidth / 2;
      gsap.to(track, { x: -w, duration: 25, ease: 'none', repeat: -1 });
    });
  }

  /* ---------------- FAQ Accordion ---------------- */
  document.querySelectorAll('.faq-item').forEach((item) => {
    const q = item.querySelector('.faq-q');
    const a = item.querySelector('.faq-a');
    if (!q || !a) return;
    q.addEventListener('click', () => {
      const isOpen = item.classList.contains('open');
      document.querySelectorAll('.faq-item.open').forEach((openItem) => {
        if (openItem !== item) {
          openItem.classList.remove('open');
          openItem.querySelector('.faq-a').style.maxHeight = null;
        }
      });
      if (isOpen) {
        item.classList.remove('open');
        a.style.maxHeight = null;
      } else {
        item.classList.add('open');
        a.style.maxHeight = a.scrollHeight + 'px';
      }
    });
  });

  /* ---------------- Donation Form Controls ---------------- */
  document.querySelectorAll('.amount-pill').forEach((pill) => {
    pill.addEventListener('click', () => {
      const group = pill.closest('[data-amount-group]') || pill.parentElement;
      if (group) {
        group.querySelectorAll('.amount-pill').forEach(p => p.classList.remove('active'));
      }
      pill.classList.add('active');
      const customInput = document.querySelector('#customAmount');
      if (customInput && pill.dataset.amount && pill.dataset.amount !== 'custom') {
        customInput.value = pill.dataset.amount;
      }
    });
  });

  document.querySelectorAll('.toggle-pill').forEach((tp) => {
    tp.addEventListener('click', () => {
      const group = tp.closest('.toggle-pill-group');
      if (group) {
        group.querySelectorAll('.toggle-pill').forEach(p => p.classList.remove('active'));
      }
      tp.classList.add('active');
    });
  });

  document.querySelectorAll('.pay-method').forEach((pm) => {
    pm.addEventListener('click', () => {
      const group = pm.closest('[data-pay-group]') || pm.parentElement;
      if (group) {
        group.querySelectorAll('.pay-method').forEach(p => p.classList.remove('active'));
      }
      pm.classList.add('active');
      const radio = pm.querySelector('input[type=radio]');
      if (radio) radio.checked = true;
    });
  });

  /* ---------------- Blog Category Filter ---------------- */
  const categoryPills = document.querySelectorAll('[data-blog-filter]');
  const blogCards = document.querySelectorAll('[data-blog-category]');
  const filterCountEl = document.querySelector('#filterCount');

  if (categoryPills.length > 0 && blogCards.length > 0) {
    categoryPills.forEach((pill) => {
      pill.addEventListener('click', (e) => {
        e.preventDefault();
        categoryPills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        const cat = pill.getAttribute('data-blog-filter');
        let visibleCount = 0;

        blogCards.forEach((cardWrapper) => {
          const cardCat = cardWrapper.getAttribute('data-blog-category');
          if (cat === 'all' || cardCat === cat) {
            cardWrapper.style.display = 'block';
            visibleCount++;
            if (typeof gsap !== 'undefined') {
              gsap.fromTo(cardWrapper, { opacity: 0, scale: 0.95, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: 'power2.out' });
            }
          } else {
            cardWrapper.style.display = 'none';
          }
        });

        if (filterCountEl) {
          filterCountEl.textContent = `Showing ${visibleCount} Dispatch${visibleCount === 1 ? '' : 'es'}`;
        }
      });
    });
  }

  /* ---------------- Password Visibility Toggle ---------------- */
  document.querySelectorAll('.pw-toggle').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      const targetSelector = btn.getAttribute('data-target');
      if (!targetSelector) return;
      const input = document.querySelector(targetSelector);
      if (!input) return;

      const isPw = input.type === 'password';
      input.type = isPw ? 'text' : 'password';

      const icon = btn.querySelector('i');
      if (icon) {
        icon.className = isPw ? 'bi bi-eye-slash' : 'bi bi-eye';
      }
    });
  });

  /* ---------------- Form Submission Feedback ---------------- */
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll('[required]').forEach(field => {
        if (!field.value.trim()) {
          valid = false;
          field.style.borderColor = '#dc3545';
          field.addEventListener('input', function handler() {
            field.style.borderColor = '';
            field.removeEventListener('input', handler);
          }, { once: true });
        }
        if (field.type === 'email' && field.value.trim()) {
          if (!/^[^\s@]+@[^\s@]+\.com$/.test(field.value.trim())) {
            valid = false;
            field.style.borderColor = '#dc3545';
            field.addEventListener('input', function handler() {
              field.style.borderColor = '';
              field.removeEventListener('input', handler);
            }, { once: true });
          }
        }
      });
      if (!valid) return;
      const btn = form.querySelector('button[type=submit]');
      if (btn) {
        const originalText = btn.innerHTML;
        btn.innerHTML = '<i class="bi bi-check-circle-fill"></i> Processing...';
        btn.disabled = true;
        setTimeout(() => {
          btn.innerHTML = '<i class="bi bi-check-circle-fill"></i> Success!';
          btn.classList.add('btn-gold');
          setTimeout(() => {
            window.location.href = '404.html';
          }, 1000);
        }, 800);
      }
    });
  });

  /* ---------------- Desktop Tilt Effect ---------------- */
  if (typeof gsap !== 'undefined' && window.matchMedia('(min-width: 992px)').matches) {
    document.querySelectorAll('.tilt-card').forEach((card) => {
      card.addEventListener('mousemove', (e) => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        gsap.to(card, { rotateY: x * 6, rotateX: -y * 6, transformPerspective: 800, duration: 0.4, ease: 'power2.out' });
      });
      card.addEventListener('mouseleave', () => {
        gsap.to(card, { rotateY: 0, rotateX: 0, duration: 0.5, ease: 'power2.out' });
      });
    });
  }

  /* ---------------- Content buttons → 404 (excl nav, footer, login, register, dashboard) ---------------- */
  const page = window.location.pathname.split('/').pop();
  if (!['login.html', 'register.html', 'dashboard.html', '404.html'].includes(page)) {
    document.addEventListener('click', function(e) {
      const link = e.target.closest('a, button');
      if (!link) return;
      if (link.closest('.navbar-stackly') || link.closest('.footer-stackly') || link.closest('.mobile-menu')) return;
      if (link.closest('.blog-filter-btn') || link.closest('[data-blog-filter]')) return;
      if (link.closest('form[data-demo-form]')) return;
      if (link.closest('.back-to-top')) return;
      if (link.closest('.breadcrumb-custom')) return;
      e.preventDefault();
      window.location.href = '404.html';
    });
  }

});


  /* ---------------- Homepage 80G Tax Calculator ---------------- */
  window.calcTax = function(amt, btnEl) {
    if (btnEl) {
      document.querySelectorAll('.tax-amt-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      const customInput = document.getElementById('customTaxAmt');
      if (customInput) customInput.value = amt;
    }
    
    let numAmt = parseFloat(amt) || 0;
    if (numAmt < 0) numAmt = 0;
    
    // 80G allows 50% deduction of donation amount from taxable income. At 30% tax slab:
    const taxDeduction = numAmt * 0.50 * 0.30;
    const netCost = numAmt - taxDeduction;
    
    const taxSavedEl = document.getElementById('calcTaxSaved');
    const netCostEl = document.getElementById('calcNetCost');
    const titleEl = document.getElementById('calcImpactTitle');
    const descEl = document.getElementById('calcImpactDesc');
    
    if (taxSavedEl) taxSavedEl.textContent = '₹' + Math.round(taxDeduction).toLocaleString();
    if (netCostEl) netCostEl.textContent = '₹' + Math.round(netCost).toLocaleString();
    
    if (titleEl && descEl) {
      if (numAmt >= 50000) {
        titleEl.textContent = "1 Full Solar Borehole Unit Funded";
        descEl.textContent = "Provides clean drinking water for an entire village of 450 residents for 15+ years.";
      } else if (numAmt >= 25000) {
        titleEl.textContent = "Full-Year Schooling for 5 Girls";
        descEl.textContent = "Covers tuition, uniforms, digital tablet, and daily transport for 5 rural students.";
      } else if (numAmt >= 12000) {
        titleEl.textContent = "Emergency Relief Kit for 6 Families";
        descEl.textContent = "Provides 1 month of food rations, clean water purification kits, and emergency shelter.";
      } else if (numAmt >= 5000) {
        titleEl.textContent = "100 Meals + Medical Checkup";
        descEl.textContent = "Delivers nutritional meals and mobile clinic diagnostic screening for 4 children.";
      } else {
        titleEl.textContent = "50 Meals Provided + School Supplies";
        descEl.textContent = "Covers 1 month of clean drinking water and nutritious meals for 2 children in need.";
      }
    }
  };
