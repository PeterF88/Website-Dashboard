document.addEventListener('DOMContentLoaded', async () => {
    const statsGrid = document.querySelector('.stats-grid');
    const tableBody = document.querySelector('#distribution-table tbody');
    const activeUsersVal = document.querySelector('#active-users-val');
    const totalEntriesVal = document.querySelector('#total-entries-val');

    try {
        const response = await fetch('/api/metrics');
        const data = await response.json();

        if (data.error) {
            console.error('Error fetching metrics:', data.error);
            return;
        }

        // Update Summary Cards
        activeUsersVal.textContent = data.active_users;
        totalEntriesVal.textContent = data.total_entries;

        // Update Table
        tableBody.innerHTML = '';
        data.distribution.forEach(item => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${item.email}</td>
                <td style="text-align: right; font-weight: 600; color: var(--accent-primary)">${item.count}</td>
            `;
            tableBody.appendChild(row);
        });

        // Simple CSS Bar Chart Representation
        renderBarChart(data.distribution);

    } catch (err) {
        console.error('Error:', err);
    }
});

function renderBarChart(distribution) {
    const chartArea = document.querySelector('.chart-area');
    if (!chartArea) return;

    chartArea.innerHTML = '';
    const maxCount = Math.max(...distribution.map(d => d.count), 1);

    distribution.slice(0, 10).forEach(item => {
        const barWrapper = document.createElement('div');
        barWrapper.style.marginBottom = '1rem';

        const label = document.createElement('div');
        label.style.fontSize = '0.85rem';
        label.style.color = 'var(--text-dim)';
        label.style.marginBottom = '0.4rem';
        label.textContent = item.email;

        const barTrack = document.createElement('div');
        barTrack.style.height = '12px';
        barTrack.style.background = 'var(--border-color)';
        barTrack.style.borderRadius = '6px';
        barTrack.style.width = '100%';
        barTrack.style.overflow = 'hidden';

        const barFill = document.createElement('div');
        barFill.style.height = '100%';
        barFill.style.width = '0';
        barFill.style.background = 'linear-gradient(to right, var(--accent-primary), var(--accent-secondary))';
        barFill.style.transition = 'width 1s cubic-bezier(0.4, 0, 0.2, 1)';

        barTrack.appendChild(barFill);
        barWrapper.appendChild(label);
        barWrapper.appendChild(barTrack);
        chartArea.appendChild(barWrapper);

        // Animate width
        setTimeout(() => {
            barFill.style.width = `${(item.count / maxCount) * 100}%`;
        }, 100);
    });
}
