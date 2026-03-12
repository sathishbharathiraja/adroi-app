/**
 * AdROI | Cost-Aware AI
 * Frontend API Services - Ensuring strict alignment with backend on Port 8081
 */

// Base URL - STRICTLY http://localhost:8081
const API_BASE_URL = 'http://localhost:8081';

// API Service Class
class ApiService {
  constructor() {
    this.baseURL = API_BASE_URL;
    this.timeout = 10000; // 10 second timeout
  }

  // Generic fetch method with error handling
  async fetch(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    
    const config = {
      timeout: this.timeout,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      },
      ...options
    };

    try {
      console.log(`🌐 API Request: ${options.method || 'GET'} ${url}`);
      
      const response = await fetch(url, config);
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }
      
      const data = await response.json();
      console.log(`✅ API Response: ${endpoint}`, data);
      
      return data;
    } catch (error) {
      console.error(`❌ API Error: ${endpoint}`, error);
      throw error;
    }
  }

  // Dashboard API calls
  async getFunctionalDashboard() {
    return this.fetch('/api/functional-dashboard');
  }

  async getSystemStatus() {
    return this.fetch('/api/system-status');
  }

  // Keyword Generation API
  async generateKeywords(product, audience) {
    return this.fetch('/api/generate-keywords', {
      method: 'POST',
      body: JSON.stringify({
        product,
        audience
      })
    });
  }

  // Ad Management APIs
  async getPendingAds() {
    return this.fetch('/api/pending-ads');
  }

  async getApprovedAds() {
    return this.fetch('/api/approved-ads');
  }

  async approveAdWithPersistence(adData) {
    return this.fetch('/api/approve-ad-with-persistence', {
      method: 'POST',
      body: JSON.stringify(adData)
    });
  }

  // Simulation API
  async simulateAdPerformance(adData) {
    return this.fetch('/api/simulate-ad-performance', {
      method: 'POST',
      body: JSON.stringify(adData)
    });
  }

  // Weighted Score API
  async calculateWeightedScore(adData) {
    return this.fetch('/api/calculate-weighted-score', {
      method: 'POST',
      body: JSON.stringify(adData)
    });
  }
}

// Export singleton instance
const apiService = new ApiService();

export default apiService;

// Export individual methods for convenience
export const getFunctionalDashboard = apiService.getFunctionalDashboard.bind(apiService);
export const getSystemStatus = apiService.getSystemStatus.bind(apiService);
export const generateKeywords = apiService.generateKeywords.bind(apiService);
export const getPendingAds = apiService.getPendingAds.bind(apiService);
export const getApprovedAds = apiService.getApprovedAds.bind(apiService);
export const approveAdWithPersistence = apiService.approveAdWithPersistence.bind(apiService);
export const simulateAdPerformance = apiService.simulateAdPerformance.bind(apiService);
export const calculateWeightedScore = apiService.calculateWeightedScore.bind(apiService);
