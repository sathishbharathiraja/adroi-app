import React, { useState } from 'react';
import { Sparkles, AlertCircle, CheckCircle, Brain, TrendingUp, Target, Zap } from 'lucide-react';
import API_CONFIG from '../apiConfig';

function AdGenerator({ onAdGenerated }) {
  const [formData, setFormData] = useState({
    product: '',
    audience: '',
    budget: 1000,
    keywords: '',
    estimated_clicks: 300
  });
  
  const [generating, setGenerating] = useState(false);
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setGenerating(true);
    
    try {
      console.log('=== GENERATING AD ===');
      console.log('Form data:', formData);
      
      const data = await API_CONFIG.fetchWithFallback('/api/generate-ad', {
        method: 'POST',
        body: JSON.stringify(formData)
      });
      
      console.log('Ad generation successful:', data);
      setResult(data);
      
      if (data.generated) {
        onAdGenerated(data);
      }
    } catch (error) {
      console.error('=== AD GENERATION FAILED ===', error);
      
      // Use enhanced demo data for browser preview
      const enhancedDemoData = API_CONFIG.getEnhancedDemoData('/api/generate-ad');
      if (enhancedDemoData && formData) {
        const personalizedDemoData = enhancedDemoData(formData);
        console.log('🎭 Using enhanced ad generation demo data:', personalizedDemoData);
        setResult(personalizedDemoData);
        
        // Still trigger onAdGenerated for demo workflow
        if (personalizedDemoData.generated) {
          onAdGenerated(personalizedDemoData);
        }
      } else {
        // Fallback to basic demo
        setResult({
          error: true,
          message: 'Failed to generate ad. Using basic demo mode.',
          demo_mode: true
        });
      }
    } finally {
      setGenerating(false);
    }
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'budget' || name === 'estimated_clicks' 
        ? parseFloat(value) || 0 
        : value
    }));
  };

  return (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <div className="flex items-center space-x-3 mb-6">
          <Brain className="w-6 h-6 text-blue-400" />
          <h2 className="text-2xl font-bold">AI-Powered Ad Generation</h2>
          {result?.demo_mode && (
            <span className="px-2 py-1 bg-yellow-500/20 border border-yellow-500/50 rounded-full text-xs text-yellow-400">
              Demo Mode
            </span>
          )}
        </div>
        
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-2">Product/Service</label>
              <input
                type="text"
                name="product"
                value={formData.product}
                onChange={handleInputChange}
                className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
                placeholder="e.g., Cloud Analytics Platform"
                required
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium mb-2">Target Audience</label>
              <input
                type="text"
                name="audience"
                value={formData.audience}
                onChange={handleInputChange}
                className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
                placeholder="e.g., Small Business Owners"
                required
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium mb-2">Budget ($)</label>
              <input
                type="number"
                name="budget"
                value={formData.budget}
                onChange={handleInputChange}
                className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
                min="100"
                step="100"
                required
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium mb-2">Estimated Clicks</label>
              <input
                type="number"
                name="estimated_clicks"
                value={formData.estimated_clicks}
                onChange={handleInputChange}
                className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
                min="10"
                step="10"
              />
            </div>
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-2">Keywords</label>
            <textarea
              name="keywords"
              value={formData.keywords}
              onChange={handleInputChange}
              className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
              placeholder="e.g., analytics, business intelligence, data visualization"
              rows="3"
              required
            />
          </div>
          
          <button
            type="submit"
            disabled={generating}
            className="glass-button flex items-center space-x-2"
          >
            <Sparkles className="w-5 h-5" />
            <span>{generating ? 'Generating...' : 'Generate Ad with AI'}</span>
          </button>
        </form>
      </div>

      {result && (
        <div className="glass-card p-6">
          {result.error ? (
            <div className="text-center">
              <div className="text-red-400 text-xl mb-4">❌ Error</div>
              <p className="text-gray-300">{result.message}</p>
              <button 
                onClick={() => setResult(null)}
                className="mt-4 glass-button"
              >
                Try Again
              </button>
            </div>
          ) : (
            <>
              <h3 className="text-xl font-bold mb-4 flex items-center space-x-2">
                <Target className="w-5 h-5 text-green-400" />
                <span>AI Analysis Results</span>
              </h3>
          
          {/* Profit Score Alert */}
          <div className={`p-4 rounded-lg mb-4 ${
            result.profit_score > 0.7 
              ? 'bg-green-500/20 border border-green-500/50' 
              : 'bg-red-500/20 border border-red-500/50'
          }`}>
            <div className="flex items-center space-x-2">
              {result.profit_score > 0.7 ? (
                <CheckCircle className="text-green-400" />
              ) : (
                <AlertCircle className="text-red-400" />
              )}
              <span className="font-semibold">
                Profit Score: {result.profit_score} 
                {result.profit_score > 0.7 ? ' - Ad Generated!' : ' - Below Threshold (0.7)'}
              </span>
            </div>
          </div>

          {/* AI Confidence Indicator */}
          {result.ai_confidence && (
            <div className="mb-4 p-3 bg-blue-500/20 border border-blue-500/50 rounded-lg">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <Brain className="text-blue-400" />
                  <span className="font-semibold">AI Confidence</span>
                </div>
                <span className="text-blue-400 font-bold">{(result.ai_confidence * 100).toFixed(1)}%</span>
              </div>
            </div>
          )}

          {/* Metrics Grid */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="text-center">
              <div className="text-sm text-gray-400">Predicted CPC</div>
              <div className="text-xl font-bold">${result.predicted_cpc}</div>
            </div>
            <div className="text-center">
              <div className="text-sm text-gray-400">Conversion Prob.</div>
              <div className="text-xl font-bold">{(result.conversion_probability * 100).toFixed(1)}%</div>
            </div>
            <div className="text-center">
              <div className="text-sm text-gray-400">Estimated ROI</div>
              <div className="text-xl font-bold text-green-400">{result.estimated_roi}%</div>
            </div>
            <div className="text-center">
              <div className="text-sm text-gray-400">Profit Score</div>
              <div className={`text-xl font-bold ${result.profit_score > 0.7 ? 'text-green-400' : 'text-red-400'}`}>
                {result.profit_score}
              </div>
            </div>
          </div>

          {/* Performance Predictions */}
          {result.performance_predictions && (
            <div className="mb-6">
              <h4 className="font-semibold mb-3 flex items-center space-x-2">
                <TrendingUp className="w-4 h-4 text-purple-400" />
                <span>AI Performance Predictions</span>
              </h4>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                <div className="glass-card p-3 text-center">
                  <div className="text-xs text-gray-400">CTR</div>
                  <div className="font-bold">{(result.performance_predictions.ctr * 100).toFixed(1)}%</div>
                </div>
                <div className="glass-card p-3 text-center">
                  <div className="text-xs text-gray-400">Conv. Rate</div>
                  <div className="font-bold">{(result.performance_predictions.conversion_rate * 100).toFixed(1)}%</div>
                </div>
                <div className="glass-card p-3 text-center">
                  <div className="text-xs text-gray-400">Engagement</div>
                  <div className="font-bold">{(result.performance_predictions.engagement * 100).toFixed(1)}%</div>
                </div>
                <div className="glass-card p-3 text-center">
                  <div className="text-xs text-gray-400">Quality Score</div>
                  <div className="font-bold">{(result.performance_predictions.quality_score * 100).toFixed(1)}%</div>
                </div>
              </div>
            </div>
          )}

          {/* Generated Ad Copy */}
          {result.generated && result.ad_copy && (
            <div className="space-y-4">
              <h4 className="font-semibold flex items-center space-x-2">
                <Zap className="w-4 h-4 text-yellow-400" />
                <span>Generated Ad Copy</span>
              </h4>
              <div className="space-y-3">
                <div className="glass-card p-3">
                  <div className="text-sm text-gray-400">Headline</div>
                  <div className="font-bold">{result.ad_copy.headline}</div>
                </div>
                <div className="glass-card p-3">
                  <div className="text-sm text-gray-400">Description</div>
                  <div>{result.ad_copy.description}</div>
                </div>
                <div className="glass-card p-3">
                  <div className="text-sm text-gray-400">Call to Action</div>
                  <div className="font-semibold text-blue-400">{result.ad_copy.call_to_action}</div>
                </div>
              </div>
              
              {/* Ad Variations */}
              {result.variations && result.variations.length > 0 && (
                <div className="mt-4">
                  <h5 className="font-semibold mb-2">A/B Testing Variations:</h5>
                  <div className="space-y-2">
                    {result.variations.map((variation, index) => (
                      <div key={index} className="glass-card p-3 border-l-4 border-blue-500">
                        <div className="text-sm text-gray-400 mb-1">Variation {index + 1} ({variation.focus})</div>
                        <div className="font-semibold">{variation.headline}</div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
              
              <div className="mt-4 p-3 bg-yellow-500/20 border border-yellow-500/50 rounded-lg">
                <div className="flex items-center space-x-2">
                  <AlertCircle className="text-yellow-400" />
                  <span className="text-sm">
                    This ad requires human approval before deployment (Human-in-the-Loop)
                  </span>
                </div>
              </div>
            </div>
          )}

          {/* Optimization Suggestions */}
          {result.suggestions && result.suggestions.length > 0 && (
            <div className="mt-4">
              <h4 className="font-semibold mb-2 text-orange-400">Optimization Suggestions:</h4>
              <ul className="space-y-1">
                {result.suggestions.map((suggestion, index) => (
                  <li key={index} className="text-sm text-gray-300 flex items-start space-x-2">
                    <span className="text-orange-400 mt-1">•</span>
                    <span>{suggestion}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default AdGenerator;
