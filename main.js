document.addEventListener('DOMContentLoaded', function() {
    const hasSubmenuLinks = document.querySelectorAll('.has-submenu > a');
    
    hasSubmenuLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // Only apply toggle logic on mobile (breakpoint: 768px)
            if (window.innerWidth <= 768) {
                e.preventDefault();
                const parentLi = this.parentElement;
                
                // Check if it's already open
                const isOpen = parentLi.classList.contains('open');
                
                // Close all other open submenus (Accordion style)
                document.querySelectorAll('.has-submenu.open').forEach(openItem => {
                    openItem.classList.remove('open');
                });
                
                // If it wasn't open, open it now
                if (!isOpen) {
                    parentLi.classList.add('open');
                }
            }
        });
    });

    // Close the main mobile menu overlay when any link is clicked
    // (This improves UX as it provides immediate feedback)
    const allLinks = document.querySelectorAll('.nav-links a');
    const navToggle = document.getElementById('nav-toggle');
    
    allLinks.forEach(link => {
        link.addEventListener('click', function() {
            // Only if it's not a toggle link
            if (!this.parentElement.classList.contains('has-submenu') || window.innerWidth > 768) {
                if (navToggle && navToggle.checked) {
                    navToggle.checked = false;
                }
            }
        });
    });
});