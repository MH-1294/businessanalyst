// Global Data Variables
let alumniData = [];
let donationsData = [];
let charts = {}; // Store chart instances

// Initialize Dashboard
async function initDashboard() {
    try {
        // Fetch CSV data
        const [alumniRes, donationsRes] = await Promise.all([
            fetch('alumni.csv').then(res => res.text()),
            fetch('donations.csv').then(res => res.text())
        ]);

        // Parse CSV data using PapaParse
        Papa.parse(alumniRes, {
            header: true,
            skipEmptyLines: true,
            complete: function(results) {
                alumniData = results.data;
            }
        });

        Papa.parse(donationsRes, {
            header: true,
            skipEmptyLines: true,
            complete: function(results) {
                donationsData = results.data;
                // Convert amounts to numbers
                donationsData.forEach(d => d.Amount = parseFloat(d.Amount));
            }
        });

        // Initialize UI
        populateFacultyFilter();
        updateDashboard('all');

        // Add Event Listener to Filter
        document.getElementById('facultyFilter').addEventListener('change', (e) => {
            updateDashboard(e.target.value);
        });

    } catch (error) {
        console.error("Error loading data:", error);
        alert("Could not load data. Ensure alumni.csv and donations.csv are in the same folder and you are running a local server.");
    }
}

// Populate Faculty Dropdown
function populateFacultyFilter() {
    const faculties = [...new Set(alumniData.map(a => a.Faculty))].filter(Boolean).sort();
    const select = document.getElementById('facultyFilter');
    faculties.forEach(f => {
        const option = document.createElement('option');
        option.value = f;
        option.textContent = f;
        select.appendChild(option);
    });
}

// Main Update Function
function updateDashboard(facultyFilter) {
    // 1. Filter Data
    let filteredAlumni = alumniData;
    let filteredDonations = donationsData;

    if (facultyFilter !== 'all') {
        filteredAlumni = alumniData.filter(a => a.Faculty === facultyFilter);
        const validAlumniIds = new Set(filteredAlumni.map(a => a.Alumni_ID));
        filteredDonations = donationsData.filter(d => validAlumniIds.has(d.Alumni_ID));
    }

    // 2. Update KPIs
    const totalRaised = filteredDonations.reduce((sum, d) => sum + (d.Amount || 0), 0);
    const uniqueDonors = new Set(filteredDonations.map(d => d.Alumni_ID)).size;
    const avgGift = uniqueDonors > 0 ? totalRaised / uniqueDonors : 0;

    document.getElementById('kpiTotalRaised').textContent = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(totalRaised);
    document.getElementById('kpiTotalDonors').textContent = uniqueDonors.toLocaleString();
    document.getElementById('kpiAvgGift').textContent = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(avgGift);
    document.getElementById('kpiTotalAlumni').textContent = filteredAlumni.length.toLocaleString();

    // 3. Update Charts
    updateCampaignChart(filteredDonations);
    updateFacultyChart(filteredAlumni, filteredDonations, facultyFilter);
    updateTrendChart(filteredDonations);
}

// Chart: Revenue by Campaign
function updateCampaignChart(donations) {
    const campaignTotals = {};
    donations.forEach(d => {
        if (!campaignTotals[d.Campaign]) campaignTotals[d.Campaign] = 0;
        campaignTotals[d.Campaign] += d.Amount;
    });

    const labels = Object.keys(campaignTotals);
    const data = Object.values(campaignTotals);

    const ctx = document.getElementById('campaignChart').getContext('2d');
    
    if (charts.campaign) charts.campaign.destroy();
    
    charts.campaign = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Revenue ($)',
                data: data,
                backgroundColor: '#00563F',
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, ticks: { callback: function(value) { return '$' + value; } } }
            }
        }
    });
}

// Chart: Alumni Distribution (or Donor Distribution if filtered)
function updateFacultyChart(alumni, donations, currentFilter) {
    let labels = [];
    let data = [];
    let title = 'Alumni by Faculty';

    if (currentFilter === 'all') {
        // Show Alumni by Faculty
        const facultyCounts = {};
        alumni.forEach(a => {
            if (!facultyCounts[a.Faculty]) facultyCounts[a.Faculty] = 0;
            facultyCounts[a.Faculty]++;
        });
        labels = Object.keys(facultyCounts);
        data = Object.values(facultyCounts);
    } else {
        // If filtered by a faculty, show Donors vs Non-Donors instead
        title = 'Donor Participation';
        const uniqueDonors = new Set(donations.map(d => d.Alumni_ID)).size;
        labels = ['Donors', 'Non-Donors'];
        data = [uniqueDonors, alumni.length - uniqueDonors];
    }

    const ctx = document.getElementById('facultyChart').getContext('2d');
    
    if (charts.faculty) charts.faculty.destroy();
    
    charts.faculty = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: ['#FDBA12', '#00563F', '#3498db', '#9b59b6', '#e74c3c', '#2ecc71', '#95a5a6'],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { position: 'bottom' },
                title: { display: true, text: title }
            }
        }
    });
}

// Chart: Donation Trend (Last 5 Years)
function updateTrendChart(donations) {
    const yearTotals = {};
    const currentYear = new Date().getFullYear();
    
    // Initialize last 5 years
    for (let i = 4; i >= 0; i--) {
        yearTotals[currentYear - i] = 0;
    }

    donations.forEach(d => {
        if (!d.Donation_Date) return;
        const year = parseInt(d.Donation_Date.substring(0, 4));
        if (yearTotals[year] !== undefined) {
            yearTotals[year] += d.Amount;
        }
    });

    const labels = Object.keys(yearTotals);
    const data = Object.values(yearTotals);

    const ctx = document.getElementById('trendChart').getContext('2d');
    
    if (charts.trend) charts.trend.destroy();
    
    charts.trend = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Donation Volume ($)',
                data: data,
                borderColor: '#FDBA12',
                backgroundColor: 'rgba(253, 186, 18, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.3,
                pointBackgroundColor: '#00563F',
                pointRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, ticks: { callback: function(value) { return '$' + value; } } }
            }
        }
    });
}

// Boot up
document.addEventListener('DOMContentLoaded', initDashboard);

// View Switching Logic
function switchView(viewName) {
    // Hide all views
    document.querySelectorAll('.view-section').forEach(el => {
        el.style.display = 'none';
    });
    
    // Remove active class from all nav items
    document.querySelectorAll('.nav-item').forEach(el => {
        el.classList.remove('active');
    });
    
    // Show selected view
    document.getElementById('view-' + viewName).style.display = 'block';
    
    // Add active class to clicked nav item
    document.getElementById('nav-' + viewName).classList.add('active');
}
