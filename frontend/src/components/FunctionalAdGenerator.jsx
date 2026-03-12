import React, { useState } from 'react';
import { Brain, Target, DollarSign, Zap, CheckCircle, AlertCircle, TrendingUp, Sparkles } from 'lucide-react';

const FunctionalAdGenerator = () => {
  const [formData, setFormData] = useState({
    product: '',
    audience: '',
    keywords: '',
    budget: 1000,
    estimated_clicks: 500
  });
  const [generatedKeywords, setGeneratedKeywords] = useState([]);
  const [selectedKeywords, setSelectedKeywords] = useState([]);
  const [simulatedAds, setSimulatedAds] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'budget' || name === 'estimated_clicks' ? Number(value) : value
    }));
  };

  const generateKeywords = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:8081/api/generate-keywords', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          product: formData.product,
          audience: formData.audience
        })
      });

      const result = await response.json();
      
      if (result.success) {
        setGeneratedKeywords(result.keywords || []);
        // Auto-select top 5 keywords
        setSelectedKeywords(result.keywords.slice(0, 5).map(kw => kw.keyword));
      } else {
        setError('Failed to generate keywords');
      }
    } catch (error) {
      setError('Failed to connect to backend');
    } finally {
      setLoading(false);
    }
  };

  const simulateAdPerformance = async (keyword) => {
    try {
      const response = await fetch('http://localhost:8081/api/simulate-ad-performance', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          keyword: keyword,
          product: formData.product,
          audience: formData.audience,
          estimated_clicks: formData.estimated_clicks,
          relevance_score: 0.8, // Default relevance
          competition_score: 0.5, // Default competition
          estimated_cpc: 2.50
        })
      });

      const result = await response.json();
      
      if (result.success) {
        return result.simulation;
      }
    } catch (error) {
      console.error('Failed to simulate performance:', error);
    }
    return null;
  };

  const simulateSelectedKeywords = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const simulations = await Promise.all(
        selectedKeywords.map(keyword => simulateAdPerformance(keyword))
      );
      
      const validSimulations = simulations.filter(sim => sim !== null);
      setSimulatedAds(validSimulations);
    } catch (error) {
      setError('Failed to simulate ad performance');
    } finally {
      setLoading(false);
    }
  };

  const toggleKeywordSelection = (keyword) => {
    setSelectedKeywords(prev => 
      prev.includes(keyword) 
        ? prev.filter(k => k !== keyword)
        : [...prev, keyword]
    );
  };

  const KeywordCard = ({ keyword }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div className="flex-1">
          <h3 className="font-bold text-gray-900 text-lg mb-2">{keyword.keyword}</h3>
          <div className="flex flex-wrap gap-2 mb-3">
            <span className="px-2 py-1 text-xs bg-blue-100 text-blue-800 rounded">
              {keyword.intent_type}
            </span>
            <span className="px-2 py-1 text-xs bg-green-100 text-green-800 rounded">
              {keyword.search_volume}
            </span>
            <span className="px-2 py-1 text-xs bg-orange-100 text-orange-800 rounded">
              {keyword.competition} Competition
            </span>
          </div>
          <p className="text-sm text-gray-600">{keyword.reasoning}</p>
        </div>
        <div className="text-right">
          <div className="text-lg font-bold text-green-600">
            ${keyword.estimated_cpc}
          </div>
          <div className="text-xs text-gray-500">Est. CPC</div>
          <div className="text-xs text-blue-600 mt-1">
            Relevance: {keyword.relevance_score}
          </div>
        </div>
      </div>

      <div className="mt-4">
        <button
          onClick={() => toggleKeywordSelection(keyword.keyword)}
          className={`w-full px-4 py-2 rounded-lg font-medium transition-colors ${
            selectedKeywords.includes(keyword.keyword)
              ? 'bg-blue-600 text-white hover:bg-blue-700'
              : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
          }`}
        >
          {selectedKeywords.includes(keyword.keyword) ? (
            <>
              <CheckCircle className="h-4 w-4 mr-2 inline" />
              Selected
            </>
          ) : (
            <>
              <Target className="h-4 w-4 mr-2 inline" />
              Select Keyword
            </>
          )}
        </button>
      </div>
    </div>
  );

  const SimulationCard = ({ simulation }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
      <div className="flex justify-between items-start mb-4">
        <div className="flex-1">
          <h3 className="font-bold text-gray-900 text-lg mb-2">{simulation.keyword}</h3>
          <div className="flex items-center mb-2">
            <div className={`px-2 py-1 text-xs rounded ${
              simulation.efficiency_score >= 0.8 ? 'bg-green-100 text-green-800' :
              simulation.efficiency_score >= 0.6 ? 'bg-yellow-100 text-yellow-800' :
              'bg-red-100 text-red-800'
            }`}>
              Efficiency: {simulation.efficiency_score}
            </div>
          </div>
        </div>
        <div className="text-right">
          <div className="text-lg font-bold text-green-600">
            ${simulation.profit}
          </div>
          <div className="text-xs text-gray-500">Projected Profit</div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4 text-sm">
        <div>
          <span className="text-gray-600">CTR:</span>
          <span className="ml-2 font-medium">{(simulation.ctr * 100).toFixed(2)}%</span>
        </div>
        <div>
          <span className="text-gray-600">CPC:</span>
          <span className="ml-2 font-medium">${simulation.cpc}</span>
        </div>
        <div>
          <span className="text-gray-600">CVR:</span>
          <span className="ml-2 font-medium">{(simulation.cvr * 100).toFixed(2)}%</span>
        </div>
        <div>
          <span className="text-gray-600">ROI:</span>
          <span className="ml-2 font-medium">{simulation.roi}%</span>
        </div>
        <div>
          <span className="text-gray-600">Clicks:</span>
          <span className="ml-2 font-medium">{simulation.clicks}</span>
        </div>
        <div>
          <span className="text-gray-600">Conversions:</span>
          <span className="ml-2 font-medium">{simulation.conversions}</span>
        </div>
      </div>

      <div className="mt-4 pt-4 border-t border-gray-200">
        <div className="grid grid-cols-3 gap-4 text-sm">
          <div className="text-center">
            <div className="text-lg font-bold text-blue-600">${simulation.total_revenue}</div>
            <div className="text-xs text-gray-500">Revenue</div>
          </div>
          <div className="text-center">
            <div className="text-lg font-bold text-red-600">${simulation.total_cost}</div>
            <div className="text-xs text-gray-500">Cost</div>
          </div>
          <div className="text-center">
            <div className="text-lg font-bold text-green-600">${simulation.revenue_per_click}</div>
            <div className="text-xs text-gray-500">Revenue/Click</div>
          </div>
        </div>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header with Branding */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <Brain className="h-8 w-8 text-blue-600" />
              <h1 className="ml-3 text-xl font-bold text-gray-900">AdROI | Cost-Aware AI</h1>
              <span className="ml-2 px-2 py-1 text-xs bg-green-100 text-green-800 rounded-full">
                Functional Generator
              </span>
            </div>
            <div className="text-sm text-gray-600">
              Author: Sathish B | AI-Driven Keyword Generation
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Input Form */}
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 mb-8">
          <h2 className="text-lg font-bold text-gray-900 mb-6 flex items-center">
            <Sparkles className="h-5 w-5 mr-2 text-blue-600" />
            AI-Driven Keyword Generation
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Product
              </label>
              <input
                type="text"
                name="product"
                value={formData.product}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., AI Marketing Platform"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Target Audience
              </label>
              <input
                type="text"
                name="audience"
                value={formData.audience}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., Small Business Owners"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Budget ($)
              </label>
              <input
                type="number"
                name="budget"
                value={formData.budget}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                min="100"
                step="100"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Estimated Clicks
              </label>
              <input
                type="number"
                name="estimated_clicks"
                value={formData.estimated_clicks}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                min="100"
                step="50"
              />
            </div>
          </div>
          
          <div className="flex justify-center">
            <button
              onClick={generateKeywords}
              disabled={loading || !formData.product || !formData.audience}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                  Generating Keywords...
                </>
              ) : (
                <>
                  <Brain className="h-5 w-5 mr-2" />
                  Generate 10 High-Intent Keywords
                </>
              )}
            </button>
          </div>
        </div>

        {/* Error Display */}
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-8">
            <div className="flex items-center">
              <AlertCircle className="h-5 w-5 text-red-500 mr-2" />
              <span className="text-red-800">{error}</span>
            </div>
          </div>
        )}

        {/* Generated Keywords */}
        {generatedKeywords.length > 0 && (
          <div className="mb-8">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-bold text-gray-900">Generated High-Intent Keywords</h2>
              <div className="text-sm text-gray-600">
                {selectedKeywords.length} of {generatedKeywords.length} selected
              </div>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
              {generatedKeywords.map((keyword, index) => (
                <KeywordCard key={index} keyword={keyword} />
              ))}
            </div>

            {selectedKeywords.length > 0 && (
              <div className="flex justify-center">
                <button
                  onClick={simulateSelectedKeywords}
                  disabled={loading}
                  className="px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center"
                >
                  {loading ? (
                    <>
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                      Simulating Performance...
                    </>
                  ) : (
                    <>
                      <Zap className="h-5 w-5 mr-2" />
                      Simulate Performance for Selected Keywords
                    </>
                  )}
                </button>
              </div>
            )}
          </div>
        )}

        {/* Simulated Performance */}
        {simulatedAds.length > 0 && (
          <div>
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-bold text-gray-900">Real Metrics Tracking (CTR & CPC)</h2>
              <div className="text-sm text-gray-600">
                Using probability distribution based on keyword relevance
              </div>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {simulatedAds.map((simulation, index) => (
                <SimulationCard key={index} simulation={simulation} />
              ))}
            </div>
          </div>
        )}

        {/* Info Section */}
        <div className="mt-8 bg-blue-50 rounded-xl p-6 border border-blue-200">
          <h3 className="text-lg font-bold text-blue-900 mb-4">How Functional Generation Works</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="flex items-start">
              <Brain className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">AI-Driven Keywords</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Gemini 1.5 Flash generates 10 high-intent keywords with intent classification
                </p>
              </div>
            </div>
            <div className="flex items-start">
              <Target className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">Cost Analysis</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Calculate Estimated CPC and Competition Score from ad_history.csv patterns
                </p>
              </div>
            </div>
            <div className="flex items-start">
              <Zap className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">Real Simulation</h4>
                <p className="text-sm text-blue-800 mt-1">
                  CTR = (RelevanceScore × 0.05) + RandomNoise
                </p>
              </div>
            </div>
            <div className="flex items-start">
              <DollarSign className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">Dynamic CPC</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Higher competition keywords result in higher predicted CPC
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FunctionalAdGenerator;
