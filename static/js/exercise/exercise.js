/**
 * Linux Mastery - Exercise Module
 */

const Exercise = {
    /**
     * Track selected choices
     */
    selectedChoices: new Set(),
    
    /**
     * Initialize exercise page
     */
    init: function() {
        this.bindChoiceEvents();
        this.restoreSelections();
    },
    
    /**
     * Bind click events to choices
     */
    bindChoiceEvents: function() {
        const choices = document.querySelectorAll('.choice-item input');
        choices.forEach(input => {
            input.addEventListener('change', (e) => {
                const questionId = input.name.replace('question_', '');
                
                if (input.type === 'radio') {
                    this.selectedChoices.delete(questionId);
                }
                
                if (input.checked) {
                    this.selectedChoices.add(`${questionId}_${input.value}`);
                } else {
                    this.selectedChoices.delete(`${questionId}_${input.value}`);
                }
            });
        });
    },
    
    /**
     * Restore previous selections (if any)
     */
    restoreSelections: function() {
        const lastAttempt = document.querySelector('[data-last-attempt]');
        if (lastAttempt && lastAttempt.dataset.selections) {
            const selections = JSON.parse(lastAttempt.dataset.selections);
            selections.forEach(id => {
                const input = document.getElementById(id);
                if (input) {
                    input.checked = true;
                    input.dispatchEvent(new Event('change'));
                }
            });
        }
    },
    
    /**
     * Validate exercise before submit
     */
    validate: function() {
        const unanswered = [];
        const questions = document.querySelectorAll('.quiz-question, .exercise-card');
        
        questions.forEach((question, index) => {
            const inputs = question.querySelectorAll('input[type="radio"], input[type="checkbox"]');
            const textareas = question.querySelectorAll('textarea');
            const questionId = inputs[0]?.name?.replace('question_', '') || index;
            
            let answered = false;
            inputs.forEach(input => {
                if (input.checked) answered = true;
            });
            textareas.forEach(ta => {
                if (ta.value.trim()) answered = true;
            });
            
            if (!answered) {
                unanswered.push(index + 1);
            }
        });
        
        return {
            valid: unanswered.length === 0,
            unanswered: unanswered
        };
    },
    
    /**
     * Show validation message
     */
    showValidation: function(unanswered) {
        const msg = `Please answer question(s): ${unanswered.join(', ')}`;
        LM.showNotification(msg, 'error');
    }
};

/**
 * Exercise history filters
 */
const ExerciseHistory = {
    /**
     * Filter history by status
     */
    filterByStatus: function(status) {
        const rows = document.querySelectorAll('.attempts-table tbody tr');
        rows.forEach(row => {
            const statusBadge = row.querySelector('.badge');
            if (!status || (statusBadge && statusBadge.classList.contains(`badge-${status}`))) {
                row.style.display = '';
            } else {
                row.style.display = 'none';
            }
        });
    },
    
    /**
     * Sort history by date or score
     */
    sortBy: function(field, direction = 'desc') {
        const tbody = document.querySelector('.attempts-table tbody');
        const rows = Array.from(tbody.querySelectorAll('tr'));
        
        rows.sort((a, b) => {
            let aVal, bVal;
            
            if (field === 'date') {
                aVal = new Date(a.querySelector('td:nth-child(5)').textContent);
                bVal = new Date(b.querySelector('td:nth-child(5)').textContent);
            } else if (field === 'score') {
                aVal = parseFloat(a.querySelector('td:nth-child(3)').textContent);
                bVal = parseFloat(b.querySelector('td:nth-child(3)').textContent);
            }
            
            return direction === 'desc' ? bVal - aVal : aVal - bVal;
        });
        
        rows.forEach(row => tbody.appendChild(row));
    }
};

document.addEventListener('DOMContentLoaded', function() {
    const exerciseCard = document.querySelector('.exercise-card');
    if (exerciseCard) {
        Exercise.init();
    }
});
