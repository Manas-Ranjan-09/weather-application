document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('city-input');
    const searchForm = document.getElementById('search-form');
    const spinnerOverlay = document.getElementById('spinner-overlay');

    // Auto-focus the search box on page load
    if (searchInput) {
        searchInput.focus();
        
        // Move cursor to the end of the text if input already contains a value
        const val = searchInput.value;
        searchInput.value = '';
        searchInput.value = val;
    }

    // Client-side validation & loading animation trigger
    if (searchForm) {
        searchForm.addEventListener('submit', (event) => {
            const query = searchInput.value.trim();

            if (!query) {
                event.preventDefault();
                searchInput.classList.add('is-invalid');
                
                // Create a temporary alert if there isn't one already
                if (!document.getElementById('empty-search-alert')) {
                    const alertDiv = document.createElement('div');
                    alertDiv.id = 'empty-search-alert';
                    alertDiv.className = 'alert custom-alert alert-dismissible fade show mt-3';
                    alertDiv.role = 'alert';
                    alertDiv.innerHTML = `
                        <strong>Error:</strong> Please enter a city name to search.
                        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
                    `;
                    searchForm.parentNode.insertBefore(alertDiv, searchForm.nextSibling);
                }
                return;
            }

            searchInput.classList.remove('is-invalid');

            // Show glassmorphism loading spinner overlay
            if (spinnerOverlay) {
                spinnerOverlay.style.display = 'flex';
            }
        });

        // Reset invalid class when user starts typing
        if (searchInput) {
            searchInput.addEventListener('input', () => {
                searchInput.classList.remove('is-invalid');
                const emptyAlert = document.getElementById('empty-search-alert');
                if (emptyAlert) {
                    emptyAlert.remove();
                }
            });
        }
    }
});
