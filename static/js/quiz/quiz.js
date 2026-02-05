/**
 * Linux Mastery - Quiz Timer Module
 */

const QuizTimer = {
    timerElement: null,
    timeRemaining: 0,
    intervalId: null,
    originalTime: 0,
    
    /**
     * Initialize timer
     */
    init: function(minutes, elementId = 'quiz-timer') {
        if (!minutes) return;
        
        this.timerElement = document.getElementById(elementId);
        if (!this.timerElement) return;
        
        this.originalTime = minutes * 60;
        this.timeRemaining = this.originalTime;
        this.start();
    },
    
    /**
     * Start countdown
     */
    start: function() {
        this.updateDisplay();
        this.intervalId = setInterval(() => {
            this.timeRemaining--;
            this.updateDisplay();
            
            if (this.timeRemaining <= 0) {
                this.submitQuiz();
            }
        }, 1000);
    },
    
    /**
     * Update timer display
     */
    updateDisplay: function() {
        if (!this.timerElement) return;
        
        const minutes = Math.floor(this.timeRemaining / 60);
        const seconds = this.timeRemaining % 60;
        const timeString = `${minutes}:${seconds.toString().padStart(2, '0')}`;
        
        this.timerElement.textContent = `Time: ${timeString}`;
        
        if (this.timeRemaining < 60) {
            this.timerElement.style.background = '#e74c3c';
        } else if (this.timeRemaining < 300) {
            this.timerElement.style.background = '#f39c12';
        }
    },
    
    /**
     * Submit quiz automatically
     */
    submitQuiz: function() {
        clearInterval(this.intervalId);
        
        const form = document.querySelector('form[action*="quiz_submit"]');
        if (form) {
            form.submit();
        } else {
            const submitBtn = document.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.click();
            }
        }
    },
    
    /**
     * Stop timer
     */
    stop: function() {
        if (this.intervalId) {
            clearInterval(this.intervalId);
        }
    },
    
    /**
     * Get remaining time in seconds
     */
    getRemainingTime: function() {
        return this.timeRemaining;
    }
};

/**
 * Quiz answer tracking
 */
const QuizAnswers = {
    answers: {},
    
    /**
     * Track answer for question
     */
    setAnswer: function(questionId, answer) {
        this.answers[questionId] = answer;
    },
    
    /**
     * Get all answers
     */
    getAnswers: function() {
        return this.answers;
    },
    
    /**
     * Check if all questions answered
     */
    allAnswered: function(totalQuestions) {
        return Object.keys(this.answers).length === totalQuestions;
    },
    
    /**
     * Clear all answers
     */
    clear: function() {
        this.answers = {};
    }
};

/**
 * Initialize quiz page
 */
document.addEventListener('DOMContentLoaded', function() {
    const timerElement = document.getElementById('quiz-timer');
    if (timerElement && timerElement.dataset.time) {
        QuizTimer.init(parseInt(timerElement.dataset.time));
    }
});
