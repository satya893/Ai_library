document.addEventListener('DOMContentLoaded', function () {
    const searchInput = document.getElementById('searchInput');
    const toolCards = document.querySelectorAll('.tool-card');

    if (searchInput) {
        searchInput.addEventListener('input', function (e) {
            const searchTerm = e.target.value.toLowerCase();

            toolCards.forEach(card => {
                const toolName = card.querySelector('.tool-name').textContent.toLowerCase();
                const toolDesc = card.querySelector('.tool-description').textContent.toLowerCase();
                // Check if close return null
                const parentSection = card.closest('.category-section');

                if (toolName.includes(searchTerm) || toolDesc.includes(searchTerm)) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });

            // Hide empty sections
            document.querySelectorAll('.category-section').forEach(section => {
                const visibleCards = section.querySelectorAll('.tool-card[style="display: flex;"]');
                const allCards = section.querySelectorAll('.tool-card');

                let hasVisible = false;
                allCards.forEach(card => {
                    if (card.style.display !== 'none') {
                        hasVisible = true;
                    }
                });

                if (hasVisible) {
                    section.style.display = 'block';
                } else {
                    section.style.display = 'none';
                }
            });
        });
    }

    // Theme Toggle Logic
    const themeToggleBtn = document.getElementById('themeToggle');
    const themeIcon = themeToggleBtn ? themeToggleBtn.querySelector('span') : null;
    const htmlElement = document.documentElement;

    // Check for saved theme preference or system preference
    const savedTheme = localStorage.getItem('theme');
    const systemPrefersLight = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches;

    if (savedTheme === 'light' || (!savedTheme && systemPrefersLight)) {
        htmlElement.setAttribute('data-theme', 'light');
        if (themeIcon) themeIcon.textContent = '☀️';
    }

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const currentTheme = htmlElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';

            htmlElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);

            // Update Icon
            if (themeIcon) {
                themeIcon.textContent = newTheme === 'light' ? '☀️' : '🌙';
            }
        });
    }

    // Add function to window scope so onclick works
    window.toggleBookmark = function (event, btn) {
        event.preventDefault(); // Prevent link click if nested (though button is outside anchor in my edit, but safe to verify)
        event.stopPropagation(); // Stop bubble

        const toolId = btn.getAttribute('data-tool-id');

        // Ensure user is logged in (frontend check, backend will 403/redirect if not)
        // Ideally we check a global variable or handle redirect, but for now simple fetch

        fetch(`/toggle_bookmark/${toolId}/`, {
            method: 'POST',
            headers: {
                'X-CSRFToken': getCookie('csrftoken'),
                'Content-Type': 'application/json'
            }
        })
            .then(response => {
                if (response.redirected) {
                    window.location.href = response.url; // Redirect to login if needed
                    return;
                }
                return response.json();
            })
            .then(data => {
                if (data.is_bookmarked) {
                    btn.style.color = 'var(--primary-color)';
                    btn.innerHTML = '♥';
                } else {
                    btn.style.color = 'var(--text-secondary)';
                    btn.innerHTML = '♡';
                }
            })
            .catch(error => console.error('Error:', error));
    };

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                // Does this cookie string begin with the name we want?
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});
