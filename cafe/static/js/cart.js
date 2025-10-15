document.addEventListener('DOMContentLoaded', function () {
  function refreshCartFragment() {
    fetch('/cart/fragment/')
      .then(res => res.text())
      .then(html => {
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');
        const newPanel = doc.getElementById('cart-panel');
        const oldPanel = document.getElementById('cart-panel');
        if (oldPanel && newPanel) {
          oldPanel.replaceWith(newPanel);
          attachAjaxForms();
        }
      })
      .catch(err => console.error('Failed to refresh cart fragment', err));
  }

  function attachAjaxForms() {
    document.querySelectorAll('form[action^="/add-to-cart/"]').forEach(form => {
      if (form.dataset.ajaxBound) return;
      form.dataset.ajaxBound = '1';
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        const action = form.action;
        const formData = new FormData(form);
        fetch(action, {
          method: 'POST',
          headers: {
            'X-Requested-With': 'XMLHttpRequest'
          },
          body: formData
        }).then(res => res.json())
          .then(data => {
           
            const badge = document.querySelector('.cart-count');
            if (badge && data.cart_count !== undefined) badge.textContent = data.cart_count;
          
            refreshCartFragment();
          }).catch(err => console.error('AJAX add-to-cart failed', err));
      });
    });
  }

 
  attachAjaxForms();
});
