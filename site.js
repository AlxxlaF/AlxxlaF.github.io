// Portfolio d'Alexandre Fernandes : script commun à l'accueil et aux pages de projet

// Apparition au défilement (accueil), une seule fois par élément
const blocs = document.querySelectorAll('.reveal');
if (blocs.length) {
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }, { rootMargin: '0px 0px -8% 0px' });
  blocs.forEach((el) => io.observe(el));
}

// Halo qui suit le pointeur sur les cartes (décoratif, souris seulement)
if (matchMedia('(hover: hover)').matches) {
  document.querySelectorAll('.card').forEach((card) => {
    card.addEventListener('pointermove', (ev) => {
      const r = card.getBoundingClientRect();
      card.style.setProperty('--x', (ev.clientX - r.left) + 'px');
      card.style.setProperty('--y', (ev.clientY - r.top) + 'px');
    });
  });
}

// Démo vidéo : sans script, ou si la page est ouverte comme simple fichier, le lien mène à YouTube.
// Servie par un site web, la vidéo se lit sur place, et rien n'est chargé depuis YouTube avant le clic.
if (location.protocol.startsWith('http')) {
  document.querySelectorAll('.video').forEach((v) => {
    const lien = v.querySelector('a');
    lien.addEventListener('click', (ev) => {
      ev.preventDefault();
      const f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + v.dataset.yt + '?autoplay=1&rel=0';
      f.title = v.dataset.titre || 'Vidéo';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.allowFullscreen = true;
      lien.hidden = true;
      v.appendChild(f);
    });
  });
}

// Visionneuse : un clic sur une capture l'affiche en grand (Échap, clic ou bouton pour fermer)
const captures = document.querySelectorAll('.p-cover img, .gallery img, .figure img');
if (captures.length) {
  const boite = document.createElement('dialog');
  boite.className = 'lightbox';
  boite.setAttribute('aria-label', 'Image agrandie');
  boite.innerHTML = '<button class="lb-close" type="button" aria-label="Fermer l\'image"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button><figure><img alt=""><figcaption></figcaption></figure>';
  document.body.appendChild(boite);
  const grande = boite.querySelector('img');
  const legende = boite.querySelector('figcaption');
  boite.addEventListener('click', () => boite.close());
  boite.addEventListener('close', () => { grande.removeAttribute('src'); });
  captures.forEach((im) => {
    im.classList.add('zoomable');
    im.tabIndex = 0;
    im.setAttribute('role', 'button');
    im.setAttribute('aria-label', 'Agrandir : ' + (im.alt || 'image'));
    const ouvrir = () => {
      grande.src = im.currentSrc || im.src;
      grande.alt = im.alt;
      const fig = im.closest('figure');
      const texte = fig && fig.querySelector('figcaption') ? fig.querySelector('figcaption').textContent : im.alt;
      legende.textContent = texte || '';
      legende.hidden = !texte;
      boite.showModal();
    };
    im.addEventListener('click', ouvrir);
    im.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); ouvrir(); } });
  });
}
