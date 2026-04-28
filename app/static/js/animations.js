const Animations = {
    // Page Transitions
    fadeTransition: (target) => {
        return anime({
            targets: target,
            opacity: [0, 1],
            translateY: [20, 0],
            duration: 600,
            easing: 'easeOutQuad'
        });
    },

    // Card Entry
    animateCards: (selector) => {
        anime({
            targets: selector,
            opacity: [0, 1],
            translateY: [20, 0],
            delay: anime.stagger(100),
            easing: 'easeOutQuad',
            duration: 500
        });
    },

    // Button Feedback
    buttonClick: (el) => {
        anime({
            targets: el,
            scale: [1, 0.96, 1],
            duration: 150,
            easing: 'easeInOutQuad'
        });
    },

    // Result Reveal
    animateResult: (selector) => {
        anime({
            targets: selector,
            opacity: [0, 1],
            translateY: [30, 0],
            duration: 400,
            easing: 'easeOutQuad'
        });
    },

    // Probability Bar
    animateProbBar: (selector, value) => {
        anime({
            targets: selector,
            width: [0, value + '%'],
            duration: 800,
            easing: 'easeOutQuad'
        });
    },

    // Staggered List Items
    animateStagger: (selector) => {
        anime({
            targets: selector,
            opacity: [0, 1],
            translateX: [-10, 0],
            delay: anime.stagger(50),
            easing: 'easeOutQuad'
        });
    }
};

// Global button listener for feedback
document.addEventListener('click', (e) => {
    if (e.target.closest('button')) {
        Animations.buttonClick(e.target.closest('button'));
    }
});
