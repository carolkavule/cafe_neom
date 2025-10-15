(function(){
  document.addEventListener('DOMContentLoaded', function(){
    const track = document.querySelector('.carousel-track');
    if(!track) return;
    const slides = Array.from(track.children);
    const prevBtn = document.querySelector('.prev-btn');
    const nextBtn = document.querySelector('.next-btn');
    const dotsContainer = document.querySelector('.carousel-dots');
    let currentIndex = 0;

    function createDots() {
      dotsContainer.innerHTML = '';
      slides.forEach((_, idx) => {
        const dot = document.createElement('button');
        dot.className = 'dot' + (idx === 0 ? ' active' : '');
        dot.setAttribute('data-index', idx);
        dot.addEventListener('click', () => goTo(idx));
        dotsContainer.appendChild(dot);
      });
    }

    function update() {
      const container = document.querySelector('.carousel-container-inner');
      const containerWidth = container ? container.getBoundingClientRect().width : slides[0].getBoundingClientRect().width;
      track.style.transform = `translateX(-${currentIndex * containerWidth}px)`;
      const dots = dotsContainer.querySelectorAll('.dot');
      dots.forEach((d, i) => d.classList.toggle('active', i === currentIndex));
    }

    function goTo(idx) {
      currentIndex = Math.max(0, Math.min(idx, slides.length - 1));
      update();
    }

  prevBtn && prevBtn.addEventListener('click', () => { goTo(currentIndex - 1); resetAutoplay(); });
  nextBtn && nextBtn.addEventListener('click', () => { goTo(currentIndex + 1); resetAutoplay(); });

    window.addEventListener('resize', update);

 
  slides.forEach(s => { s.style.display = 'block'; s.style.verticalAlign = 'top'; });
  track.style.display = 'flex';
    track.style.transition = 'transform 0.35s ease-in-out';

    createDots();
    update();

    const AUTOPLAY_INTERVAL = 4000; // ms
    let autoplayTimer = null;

    function startAutoplay() {
      if (autoplayTimer) return;
      autoplayTimer = setInterval(() => {
    
        const next = (currentIndex + 1) % slides.length;
        goTo(next);
      }, AUTOPLAY_INTERVAL);
    }

    function stopAutoplay() {
      if (!autoplayTimer) return;
      clearInterval(autoplayTimer);
      autoplayTimer = null;
    }

    function resetAutoplay() {
      stopAutoplay();
      startAutoplay();
    }

  
    const carouselContainer = document.querySelector('.carousel-container-inner') || document.querySelector('.carousel-container');
    if (carouselContainer) {
      carouselContainer.addEventListener('mouseenter', stopAutoplay);
      carouselContainer.addEventListener('mouseleave', startAutoplay);
    }

    
    startAutoplay();

    
    document.addEventListener('keydown', function(e){
      if(e.key === 'ArrowLeft') goTo(currentIndex - 1);
      if(e.key === 'ArrowRight') goTo(currentIndex + 1);
    });
  });
})();
