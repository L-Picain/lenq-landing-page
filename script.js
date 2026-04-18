// Configuración
const WHATSAPP_NUMBER = '+5213323410087';

document.addEventListener('DOMContentLoaded', ()=>{
  // año en el footer
  document.getElementById('year').textContent = new Date().getFullYear();

  // CTA principal
  const cta = document.getElementById('whatsapp-cta');
  cta.href = whatsappLink('Me interesa conocer sus productos de LENQ.');

  // botones de contacto por producto
  document.querySelectorAll('.btn-whatsapp').forEach(btn=>{
    btn.addEventListener('click', ()=>{
      const product = btn.dataset.product || 'Producto LENQ';
      let message = `Hola, estoy interesado en: ${product}. ¿Tienen stock y entrega en la ZMG?`;

      // si es tendedero, añadir variante
      if(product.toLowerCase().includes('tendedero')){
        const sel = document.querySelector('input[name="tendedero"]:checked');
        if(sel) message += ` Variante: ${sel.value}`;
      }

      window.open(whatsappLink(message), '_blank');
    });
  });

  // sticky header shadow al hacer scroll
  const siteHeader = document.querySelector('.site-header');
  const scrollThreshold = 20;

  window.addEventListener('scroll', () => {
    if (window.scrollY > scrollThreshold) {
      siteHeader.classList.add('sticky-scrolled');
    } else {
      siteHeader.classList.remove('sticky-scrolled');
    }
  }, { passive: true });

  // FAQ accordion
  document.querySelectorAll('.faq-question').forEach(button => {
    button.addEventListener('click', () => {
      const item = button.closest('.faq-item');
      item.classList.toggle('active');
    });
  });

  // Lightbox para imágenes de productos
  const lightboxOverlay = document.getElementById('lightboxOverlay');
  const lightboxImage = document.getElementById('lightboxImage');
  const lightboxClose = lightboxOverlay.querySelector('.lightbox-close');
  const lightboxPrev = lightboxOverlay.querySelector('.lightbox-nav.prev');
  const lightboxNext = lightboxOverlay.querySelector('.lightbox-nav.next');
  let currentGallery = [];
  let currentIndex = 0;

  // Variables para gestos táctiles
  let touchStartY = 0;
  let touchStartX = 0;
  let isSwiping = false;

  const productImages = document.querySelectorAll('.productos .card img');

  const getGalleryFromImage = (img) => {
    if (img.dataset.images) {
      return img.dataset.images.split(',').map(src => src.trim()).filter(Boolean);
    }

    if (img.dataset.gallery) {
      return Array.from(document.querySelectorAll(`.productos .card img[data-gallery="${img.dataset.gallery}"]`)).map(item => item.src);
    }

    return [img.src];
  };

  const updateLightbox = () => {
    lightboxImage.src = currentGallery[currentIndex];
    lightboxImage.alt = `Producto ampliado ${currentIndex + 1} de ${currentGallery.length}`;
    lightboxPrev.style.display = currentGallery.length > 1 ? 'flex' : 'none';
    lightboxNext.style.display = currentGallery.length > 1 ? 'flex' : 'none';
  };

  const openLightbox = (gallery, index) => {
    currentGallery = gallery;
    currentIndex = index;
    updateLightbox();
    lightboxOverlay.classList.add('active');
    lightboxOverlay.setAttribute('aria-hidden', 'false');
  };

  const closeLightbox = () => {
    lightboxOverlay.classList.remove('active');
    lightboxOverlay.setAttribute('aria-hidden', 'true');
  };

  const showPrevious = () => {
    currentIndex = (currentIndex - 1 + currentGallery.length) % currentGallery.length;
    updateLightbox();
  };

  const showNext = () => {
    currentIndex = (currentIndex + 1) % currentGallery.length;
    updateLightbox();
  };

  productImages.forEach(image => {
    image.style.cursor = 'zoom-in';
    image.addEventListener('click', () => {
      const gallery = getGalleryFromImage(image);
      const initialIndex = gallery.indexOf(image.src);
      openLightbox(gallery, initialIndex >= 0 ? initialIndex : 0);
    });
  });

  lightboxClose.addEventListener('click', closeLightbox);
  lightboxPrev.addEventListener('click', showPrevious);
  lightboxNext.addEventListener('click', showNext);

  lightboxOverlay.addEventListener('click', (event) => {
    if (event.target === lightboxOverlay) {
      closeLightbox();
    }
  });

  // Gestos táctiles para cerrar deslizando hacia arriba/abajo
  lightboxImage.addEventListener('touchstart', (e) => {
    touchStartY = e.touches[0].clientY;
    touchStartX = e.touches[0].clientX;
    isSwiping = true;
  });

  lightboxImage.addEventListener('touchmove', (e) => {
    if (!isSwiping) return;
    const touchY = e.touches[0].clientY;
    const touchX = e.touches[0].clientX;
    const deltaY = touchY - touchStartY;
    const deltaX = touchX - touchStartX;

    // Si el movimiento vertical es mayor que el horizontal y supera el threshold
    if (Math.abs(deltaY) > Math.abs(deltaX) && Math.abs(deltaY) > 50) {
      closeLightbox();
      isSwiping = false;
    }
  });

  lightboxImage.addEventListener('touchend', () => {
    isSwiping = false;
  });

  window.addEventListener('keydown', (event) => {
    if (!lightboxOverlay.classList.contains('active')) return;
    if (event.key === 'Escape') {
      closeLightbox();
    }
    if (event.key === 'ArrowLeft') {
      showPrevious();
    }
    if (event.key === 'ArrowRight') {
      showNext();
    }
  });
});

function whatsappLink(message){
  const base = 'https://wa.me/';
  const encoded = encodeURIComponent(message);
  // quitar signos + y espacios del número para el enlace
  const number = WHATSAPP_NUMBER.replace(/[^0-9]/g,'');
  return `${base}${number}?text=${encoded}`;
}
