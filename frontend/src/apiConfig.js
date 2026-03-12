// API Configuration with multiple fallback strategies for browser preview compatibility
export const API_CONFIG = {
  // Primary API URL (environment variable)
  getApiUrl: () => {
    const envUrl = import.meta.env.VITE_API_BASE_URL;
    console.log('Environment API URL:', envUrl);
    return envUrl || 'http://localhost:8004';
  },
  
  // Fallback URLs for different environments
  fallbackUrls: [
    'http://localhost:8004',
    'http://127.0.0.1:8004',
    'http://192.168.122.1:8004',
    'http://192.168.80.1:8004',
    'http://10.210.4.97:8004'
  ],
  
  // Browser preview special handling
  isBrowserPreview: () => {
    return window.location.hostname === '127.0.0.1' || 
           window.location.hostname.includes('localhost') ||
           window.location.port.startsWith('60');
  },
  
  // Universal API fetch with enhanced fallback logic
  fetchWithFallback: async (endpoint, options = {}) => {
    const primaryUrl = API_CONFIG.getApiUrl();
    const urls = [primaryUrl, ...API_CONFIG.fallbackUrls.filter(url => url !== primaryUrl)];
    
    console.log('=== API FETCH ATTEMPT ===');
    console.log('Endpoint:', endpoint);
    console.log('Primary URL:', primaryUrl);
    console.log('All URLs to try:', urls);
    console.log('Browser Preview:', API_CONFIG.isBrowserPreview());
    
    // For browser preview, use enhanced fetch with better error handling
    const fetchWithTimeout = (url, timeout = 8000) => {
      return Promise.race([
        fetch(url, {
          ...options,
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            ...options.headers
          },
          mode: 'cors',
          credentials: 'omit'
        }),
        new Promise((_, reject) =>
          setTimeout(() => reject(new Error('Timeout')), timeout)
        )
      ]);
    };
    
    for (const baseUrl of urls) {
      try {
        const fullUrl = `${baseUrl}${endpoint}`;
        console.log(`🔄 Trying URL: ${fullUrl}`);
        
        const response = await fetchWithTimeout(fullUrl);
        console.log(`✅ Response from ${fullUrl}:`, response.status);
        
        if (response.ok) {
          const data = await response.json();
          console.log(`🎉 Success from ${fullUrl}:`, data);
          return data;
        } else {
          console.warn(`⚠️  Failed with status ${response.status} from ${fullUrl}`);
        }
      } catch (error) {
        console.error(`❌ Error with ${baseUrl}${endpoint}:`, error.message);
        continue; // Try next URL
      }
    }
    
    console.log('=== ALL URLS FAILED - USING ENHANCED DEMO MODE ===');
    throw new Error(`All API endpoints failed for ${endpoint}`);
  },
  
  // Enhanced demo data for browser preview
  getEnhancedDemoData: (endpoint) => {
    console.log(`🎭 Using enhanced demo data for ${endpoint}`);
    
    const demoData = {
      '/api/dashboard': {
        historical_stats: {
          avg_cpc: 4.5,
          avg_roi: 5.2,
          total_revenue: 1500000,
          total_spend: 400000,
          best_keyword: 'AI automation',
          total_campaigns: 50,
          accuracy_engine: '95.0%'
        },
        performance_chart: [
          { day: 'Day 1', revenue: 2000, spend: 800, roi: 150 },
          { day: 'Day 2', revenue: 2500, spend: 900, roi: 178 },
          { day: 'Day 3', revenue: 1800, spend: 700, roi: 157 },
          { day: 'Day 4', revenue: 3200, spend: 1000, roi: 220 },
          { day: 'Day 5', revenue: 2800, spend: 950, roi: 195 },
          { day: 'Day 6', revenue: 3500, spend: 1100, roi: 218 },
          { day: 'Day 7', revenue: 3000, spend: 980, roi: 206 }
        ],
        accuracy_score: 0.85,
        ai_metrics: {
          total_ads_generated: 12,
          ai_confidence_avg: 0.88,
          approval_rate: 0.75,
          demo_mode_active: true,
          real_ai_configured: true
        }
      },
      '/api/live-metrics': {
        timestamp: new Date().toISOString(),
        active_campaigns: 3,
        current_spend: 250,
        current_revenue: 850,
        clicks_last_hour: 85,
        conversions_last_hour: 12,
        live_roi: 240,
        ai_performance: {
          ai_optimization_active: true,
          predicted_vs_actual: 0.95,
          ai_suggestions_count: 3,
          real_ai_status: 'configured'
        }
      },
      '/api/generate-ad': (formData) => ({
        error: false,
        message: 'AI generation successful (enhanced demo mode)',
        demo_mode: true,
        real_ai_configured: true,
        ad_id: 'AI_DEMO_' + Date.now(),
        generated: true,
        profit_score: 0.75 + Math.random() * 0.2,
        predicted_cpc: 3.50 + Math.random() * 2,
        conversion_probability: 0.08 + Math.random() * 0.05,
        estimated_roi: 125.0 + Math.random() * 50,
        ad_copy: {
          headline: `Transform Your ${formData.product || 'Business'} with AI`,
          description: `AI-powered solutions for maximum ROI and growth targeting ${formData.audience || 'customers'}`,
          call_to_action: 'Start Free Trial',
          focus: 'innovation'
        },
        performance_predictions: {
          ctr: 0.03 + Math.random() * 0.02,
          conversion_rate: 0.08 + Math.random() * 0.05,
          engagement: 0.75 + Math.random() * 0.2,
          quality_score: 0.85 + Math.random() * 0.1
        },
        ai_confidence: 0.80 + Math.random() * 0.15,
        variations: [
          {
            headline: `Boost Your ${formData.product || 'Business'} Today`,
            description: `AI-powered solutions for maximum ROI and growth`,
            call_to_action: "Get Started Now",
            focus: "urgency"
          },
          {
            headline: `Smart ${formData.product || 'Business'} Solutions`,
            description: `Transform your operations with intelligent automation`,
            call_to_action: "Learn More",
            focus: "value"
          }
        ],
        suggestions: [
          "Consider increasing budget for better reach",
          "Optimize keywords for better relevance",
          "Test different ad formats for higher conversion",
          `Focus on ${formData.audience || 'target audience'} for better results`
        ]
      })
    };
    
    return demoData[endpoint] || null;
  }
};

export default API_CONFIG;
