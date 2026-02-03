/**
 * Probability and quantum state utilities
 */

/**
 * Sample from probability distribution
 * @param {Object} probabilities - Dictionary mapping outcomes to probabilities
 * @returns {string} - Sampled outcome
 */
function sampleFromDistribution(probabilities) {
    const outcomes = Object.keys(probabilities);
    const probs = Object.values(probabilities);
    
    // Normalize probabilities
    const total = probs.reduce((a, b) => a + b, 0);
    const normalized = probs.map(p => p / total);
    
    // Sample
    const rand = Math.random();
    let cumulative = 0;
    
    for (let i = 0; i < normalized.length; i++) {
        cumulative += normalized[i];
        if (rand <= cumulative) {
            return outcomes[i];
        }
    }
    
    return outcomes[outcomes.length - 1];
}

/**
 * Calculate Shannon entropy from probability distribution
 * H(X) = -Σ p(x) * log2(p(x))
 * @param {Object} probabilities - Dictionary mapping outcomes to probabilities
 * @returns {number} - Entropy in bits
 */
function calculateEntropy(probabilities) {
    let entropy = 0;
    const probs = Object.values(probabilities);
    const total = probs.reduce((a, b) => a + b, 0);
    
    for (const prob of probs) {
        const normalized = prob / total;
        if (normalized > 0) {
            entropy -= normalized * Math.log2(normalized);
        }
    }
    
    return entropy;
}

/**
 * Calculate expectation value
 * E[X] = Σ x * p(x)
 * @param {Object} values - Dictionary mapping outcomes to values
 * @param {Object} probabilities - Dictionary mapping outcomes to probabilities
 * @returns {number} - Expectation value
 */
function calculateExpectationValue(values, probabilities) {
    let expectation = 0;
    
    for (const [outcome, prob] of Object.entries(probabilities)) {
        const value = values[outcome] || 0;
        expectation += value * prob;
    }
    
    return expectation;
}

/**
 * Normalize probability distribution
 * @param {Object} probabilities - Dictionary mapping outcomes to probabilities
 * @returns {Object} - Normalized probabilities
 */
function normalizeProbabilities(probabilities) {
    const total = Object.values(probabilities).reduce((a, b) => a + b, 0);
    
    if (total === 0) {
        return probabilities;
    }
    
    const normalized = {};
    for (const [outcome, prob] of Object.entries(probabilities)) {
        normalized[outcome] = prob / total;
    }
    
    return normalized;
}

/**
 * Convert position tuple string to array
 * @param {string} posStr - String like "(5, 10)"
 * @returns {Array<number>} - [x, y] coordinates
 */
function parsePositionString(posStr) {
    try {
        const match = posStr.match(/\((\d+),\s*(\d+)\)/);
        if (match) {
            return [parseInt(match[1]), parseInt(match[2])];
        }
    } catch (e) {
        console.error('Error parsing position:', e);
    }
    return [0, 0];
}

