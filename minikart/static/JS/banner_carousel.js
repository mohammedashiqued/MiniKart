document.addEventListener('DOMContentLoaded', () => {
  const carousel = document.getElementById('apple-banner-carousel');
  if (!carousel) return;

  const viewport = carousel.querySelector('.apple-viewport');
  const track = carousel.querySelector('.apple-track');
  const realSlides = Array.from(carousel.querySelectorAll('.apple-slide'));
  const dots = Array.from(carousel.querySelectorAll('.apple-dot'));

  const realCount = realSlides.length;
  if (!viewport || !track || realCount === 0) return;

  const durationMs = Number(carousel.dataset.autoplay) || 5000;
  carousel.style.setProperty('--slide-duration', `${durationMs}ms`);
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Single slide: no loop or dots needed
  if (realCount === 1) {
    track.style.transform = 'translate3d(0, 0, 0)';
    return;
  }

  // Clone boundary slides for seamless infinite forward/backward looping
  const firstClone = realSlides[0].cloneNode(true);
  const lastClone = realSlides[realCount - 1].cloneNode(true);
  firstClone.classList.remove('is-active');
  lastClone.classList.remove('is-active');
  firstClone.setAttribute('aria-hidden', 'true');
  lastClone.setAttribute('aria-hidden', 'true');
  track.appendChild(firstClone);
  track.insertBefore(lastClone, realSlides[0]);

  let current = 0;      // 0 .. realCount - 1
  let trackIndex = 1;   // 1 .. realCount (0 and realCount + 1 are clones)
  let isTransitioning = false;
  let touchStartX = 0;
  let fallbackTimer = null;

  function setTrackPosition(idx, animate) {
    track.style.transition = animate ? '' : 'none';
    track.style.transform = `translate3d(${-idx * 100}%, 0, 0)`;
    if (!animate) {
      void track.offsetWidth; // flush instant jump before re-enabling transition
    }
  }

  function restartDotProgress(activeIdx) {
    dots.forEach((dot, i) => {
      const isActive = i === activeIdx;
      const dist = Math.abs(i - activeIdx);
      dot.classList.toggle('is-active', isActive);
      dot.classList.toggle('is-far', !isActive && dist === 2 && realCount > 4);
      dot.classList.toggle('is-edge', !isActive && dist >= 3 && realCount > 4);
      dot.setAttribute('aria-selected', isActive ? 'true' : 'false');

      const fill = dot.querySelector('.apple-dot-progress');
      if (fill) {
        fill.classList.remove('is-animating');
        if (isActive && !prefersReducedMotion) {
          void fill.offsetWidth;
          fill.classList.add('is-animating');
        }
      }
    });

    if (fallbackTimer) clearTimeout(fallbackTimer);
    if (prefersReducedMotion) {
      fallbackTimer = setTimeout(() => step(1), durationMs);
    }
  }

  function step(delta) {
    if (isTransitioning) return;
    isTransitioning = true;
    trackIndex += delta;
    current = (current + delta + realCount) % realCount;
    setTrackPosition(trackIndex, true);
    restartDotProgress(current);
  }

  function goToSlide(targetIdx) {
    const normalized = ((targetIdx % realCount) + realCount) % realCount;
    if (normalized === current || isTransitioning) return;
    isTransitioning = true;
    current = normalized;
    trackIndex = normalized + 1;
    setTrackPosition(trackIndex, true);
    restartDotProgress(current);
  }

  track.addEventListener('transitionend', (e) => {
    if (e.target !== track) return;
    if (trackIndex === 0) {
      trackIndex = realCount;
      setTrackPosition(trackIndex, false);
    } else if (trackIndex === realCount + 1) {
      trackIndex = 1;
      setTrackPosition(trackIndex, false);
    }
    isTransitioning = false;
  });

  // Advance exactly when the active pill finishes filling 100%
  dots.forEach((dot) => {
    const fill = dot.querySelector('.apple-dot-progress');
    if (fill) {
      fill.addEventListener('animationend', () => {
        if (dot.classList.contains('is-active')) {
          isTransitioning = false;
          step(1);
        }
      });
    }

    dot.addEventListener('click', () => {
      isTransitioning = false;
      goToSlide(Number(dot.dataset.index));
    });
  });

  const setPaused = (paused) => carousel.classList.toggle('is-paused', paused);
  carousel.addEventListener('mouseenter', () => setPaused(true));
  carousel.addEventListener('mouseleave', () => setPaused(false));
  carousel.addEventListener('focusin', () => setPaused(true));
  carousel.addEventListener('focusout', () => setPaused(false));

  viewport.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].clientX;
  }, { passive: true });

  viewport.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(dx) > 40) {
      step(dx < 0 ? 1 : -1);
    }
  }, { passive: true });

  // Initialize cleanly at real slide 0
  setTrackPosition(trackIndex, false);
  restartDotProgress(0);
});
