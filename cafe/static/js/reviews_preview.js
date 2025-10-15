document.addEventListener('DOMContentLoaded', function () {
  const container = document.getElementById('home-latest-reviews');
  if (!container) return;

  function loadReviews() {
    fetch('/reviews/latest/')
      .then(res => res.text())
      .then(html => {
        container.innerHTML = html;
        const btn = container.querySelector('#reviews-refresh');
        if (btn) {
          btn.addEventListener('click', function () {
            loadReviews();
          });
        }
      })
      .catch(err => {
        console.error('Failed to load latest reviews', err);
      });
  }

  loadReviews();
  
  setInterval(loadReviews, 60000);
});
