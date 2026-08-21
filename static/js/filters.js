// Dynamic Pet Search and Multi-Criteria Filtering
document.addEventListener('DOMContentLoaded', () => {
    const filterForm = document.getElementById('petFilterForm');
    const searchInput = document.getElementById('searchQueryInput');
    const filterGender = document.getElementById('filterGender');
    const filterSize = document.getElementById('filterSize');
    const filterVaccination = document.getElementById('filterVaccination');
    const filterAvailability = document.getElementById('filterAvailability');
    const petCols = document.querySelectorAll('.pet-item-col');
    const gridContainer = document.getElementById('petsGridContainer');

    // Create dynamic empty state element if not present
    let dynamicEmpty = document.getElementById('dynamicEmptyState');
    if (!dynamicEmpty && gridContainer && petCols.length > 0) {
        dynamicEmpty = document.createElement('div');
        dynamicEmpty.id = 'dynamicEmptyState';
        dynamicEmpty.className = 'col-12 text-center py-5';
        dynamicEmpty.style.display = 'none';
        dynamicEmpty.innerHTML = `
            <div class="empty-state-box p-5 bg-white rounded-4 border shadow-sm mx-auto" style="max-width: 500px;">
                <i class="fas fa-search text-muted display-4 mb-3"></i>
                <h4>No pets matched your filter</h4>
                <p class="text-muted small">Try searching with a different breed, species, or clear your filters.</p>
                <a href="/adopt" class="btn btn-teal rounded-pill px-4 py-2 mt-2">Clear All Filters</a>
            </div>
        `;
        gridContainer.appendChild(dynamicEmpty);
    }

    function applyLiveFilter() {
        if (petCols.length === 0) return;

        const query = searchInput ? searchInput.value.toLowerCase().trim() : '';
        const gender = filterGender ? filterGender.value : 'All';
        const size = filterSize ? filterSize.value : 'All';
        const vaccination = filterVaccination ? filterVaccination.value : 'All';
        const availability = filterAvailability ? filterAvailability.value : 'All';

        let visibleCount = 0;

        petCols.forEach(col => {
            const textContent = col.textContent.toLowerCase();
            const petGender = col.getAttribute('data-gender') || '';
            const petSize = col.getAttribute('data-size') || '';
            const petVaccination = col.getAttribute('data-vaccination') || '';
            const petAvailability = col.querySelector('.pet-status-pill')?.textContent.trim() || '';

            const matchQuery = !query || textContent.includes(query);
            const matchGender = (gender === 'All') || (petGender.toLowerCase() === gender.toLowerCase());
            const matchSize = (size === 'All') || (petSize.toLowerCase() === size.toLowerCase());
            const matchVaccination = (vaccination === 'All') || (petVaccination.toLowerCase().includes(vaccination.toLowerCase()));
            const matchAvailability = (availability === 'All') || (petAvailability.toLowerCase() === availability.toLowerCase());

            if (matchQuery && matchGender && matchSize && matchVaccination && matchAvailability) {
                col.style.display = 'block';
                visibleCount++;
            } else {
                col.style.display = 'none';
            }
        });

        if (dynamicEmpty) {
            dynamicEmpty.style.display = (visibleCount === 0) ? 'block' : 'none';
        }
    }

    if (searchInput) {
        searchInput.addEventListener('input', applyLiveFilter);
    }
    if (filterGender) {
        filterGender.addEventListener('change', () => {
            if (filterForm) filterForm.submit();
            else applyLiveFilter();
        });
    }
    if (filterSize) {
        filterSize.addEventListener('change', () => {
            if (filterForm) filterForm.submit();
            else applyLiveFilter();
        });
    }
    if (filterVaccination) {
        filterVaccination.addEventListener('change', () => {
            if (filterForm) filterForm.submit();
            else applyLiveFilter();
        });
    }
    if (filterAvailability) {
        filterAvailability.addEventListener('change', () => {
            if (filterForm) filterForm.submit();
            else applyLiveFilter();
        });
    }
});
