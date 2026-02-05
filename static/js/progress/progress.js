/**
 * Linux Mastery - Progress Module
 */

const Progress = {
    /**
     * Animate progress bar
     */
    animateProgressBar: function(barId, targetPercentage, duration = 1000) {
        const bar = document.getElementById(barId);
        if (!bar) return;
        
        const startWidth = 0;
        const startTime = performance.now();
        
        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const easeProgress = 1 - Math.pow(1 - progress, 3);
            const currentWidth = startWidth + (targetPercentage - startWidth) * easeProgress;
            
            bar.style.width = `${currentWidth}%`;
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };
        
        requestAnimationFrame(animate);
    },
    
    /**
     * Initialize all progress bars on page
     */
    initProgressBars: function() {
        document.querySelectorAll('.progress-bar').forEach(bar => {
            const target = parseInt(bar.dataset.target || bar.style.width);
            bar.style.width = '0%';
            
            if (LM.isInViewport(bar)) {
                setTimeout(() => {
                    this.animateProgressBar(bar.id, target);
                }, 200);
            }
        });
    },
    
    /**
     * Update continue learning button state
     */
    updateContinueButton: function(enrollmentId, lessonUrl) {
        const btn = document.querySelector(`[data-enrollment="${enrollmentId}"] .continue-btn`);
        if (btn) {
            btn.href = lessonUrl;
        }
    },
    
    /**
     * Calculate overall progress
     */
    calculateOverallProgress: function(enrollments) {
        let totalLessons = 0;
        let completedLessons = 0;
        
        enrollments.forEach(e => {
            totalLessons += e.totalLessons;
            completedLessons += e.completedLessons;
        });
        
        return {
            total: totalLessons,
            completed: completedLessons,
            percentage: Math.round((completedLessons / totalLessons) * 100) || 0
        };
    },
    
    /**
     * Filter courses by progress status
     */
    filterByStatus: function(status) {
        const cards = document.querySelectorAll('.progress-card, .enrollment-card');
        cards.forEach(card => {
            const percentage = parseInt(card.dataset.progress || 0);
            
            let show = true;
            if (status === 'in_progress' && percentage === 0) show = false;
            if (status === 'completed' && percentage < 100) show = false;
            if (status === 'not_started' && percentage > 0) show = false;
            
            card.style.display = show ? '' : 'none';
        });
    },
    
    /**
     * Sort enrollments by progress or date
     */
    sortBy: function(field, direction = 'asc') {
        const container = document.querySelector('.progress-container');
        const cards = Array.from(container.querySelectorAll('.progress-card, .enrollment-card'));
        
        cards.sort((a, b) => {
            let aVal, bVal;
            
            if (field === 'progress') {
                aVal = parseInt(a.dataset.progress || 0);
                bVal = parseInt(b.dataset.progress || 0);
            } else if (field === 'date') {
                aVal = new Date(a.dataset.enrolled || 0);
                bVal = new Date(b.dataset.enrolled || 0);
            } else if (field === 'title') {
                aVal = a.querySelector('h2').textContent.toLowerCase();
                bVal = b.querySelector('h2').textContent.toLowerCase();
            }
            
            if (direction === 'desc') {
                return aVal > bVal ? -1 : aVal < bVal ? 1 : 0;
            }
            return aVal < bVal ? -1 : aVal > bVal ? 1 : 0;
        });
        
        cards.forEach(card => container.appendChild(card));
    }
};

/**
 * Progress charts (for future implementation)
 */
const ProgressCharts = {
    /**
     * Generate simple progress visualization
     */
    createSimpleChart: function(canvasId, data) {
        const canvas = document.getElementById(canvasId);
        if (!canvas) return;
        
        const ctx = canvas.getContext('2d');
        const width = canvas.width;
        const height = canvas.height;
        
        ctx.clearRect(0, 0, width, height);
        
        const completedWidth = (data.completed / data.total) * width;
        
        ctx.fillStyle = '#27ae60';
        ctx.fillRect(0, 0, completedWidth, height);
        
        ctx.fillStyle = '#ecf0f1';
        ctx.fillRect(completedWidth, 0, width - completedWidth, height);
    },
    
    /**
     * Generate circular progress
     */
    createCircularProgress: function(canvasId, percentage, color = '#27ae60') {
        const canvas = document.getElementById(canvasId);
        if (!canvas) return;
        
        const ctx = canvas.getContext('2d');
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;
        const radius = Math.min(centerX, centerY) - 10;
        
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
        ctx.strokeStyle = '#ecf0f1';
        ctx.lineWidth = 8;
        ctx.stroke();
        
        const startAngle = -Math.PI / 2;
        const endAngle = startAngle + (2 * Math.PI * percentage / 100);
        
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, startAngle, endAngle);
        ctx.strokeStyle = color;
        ctx.lineWidth = 8;
        ctx.stroke();
    }
};

document.addEventListener('DOMContentLoaded', function() {
    const progressBars = document.querySelectorAll('.progress-bar[data-target]');
    if (progressBars.length > 0) {
        Progress.initProgressBars();
    }
});
