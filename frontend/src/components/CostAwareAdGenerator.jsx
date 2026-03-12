import React, { useState } from 'react';
import { Brain, Target, DollarSign, Zap, CheckCircle, AlertCircle, TrendingUp } from 'lucide-react';

const CostAwareAdGenerator = () => {
  const [formData, setFormData] = useState({
    product: '',
    audience: '',
    keywords: '',
    budget: 1000,
    estimated_clicks: 500
  });
  const [generatedAds, setGeneratedAds] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'budget' || name === 'estimated_clicks' ? Number(value) : value
    }));
  };

  const generateCostAwareAds = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const keywords = formData.keywords.split(',').map(k => k.trim()).filter(k => k);
      
      const response = await fetch('http://localhost:8081/api/generate-cost-aware-ads', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          ...formData,
          keywords
        })
      });

      const result = await response.json();
      
      if (result.success) {
        setGeneratedAds(result.ads || []);
      } else {
        setError(result.error || 'Failed to generate ads');
      }
    } catch (error) {
      setError('Failed to connect to backend');
    } finally {
      setLoading(false);
    }
  };

  const AdCard = ({ ad, index }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div className="flex items-center">
          <div className={`p-2 rounded-lg ${
            ad.cost_filter_passed ? 'bg-green-100' : 'bg-red-100'
          }`}>
            {ad.cost_filter_passed ? (
              <CheckCircle className="h-5 w-5 text-green-600" />
            ) : (
              <AlertCircle className="h-5 w-5 text-red-600" />
            )}
          </div>
          <div className="ml-3">
            <h3 className="font-bold text-gray-900">Variation {index + 1}</h3>
            <p className="text-sm text-gray-600 capitalize">{ad.focus}</p>
          </div>
        </div>
        <div className="text-right">
          <div className="text-lg font-bold text-green-600">
            ${ad.profit?.toFixed(2) || '0.00'}
          </div>
          <div className="text-xs text-gray-500">Projected Profit</div>
        </div>
      </div>

      <div className="space-y-3">
        <div>
          <label className="text-sm font-medium text-gray-700">Headline</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {ad.headline}
          </div>
        </div>
        
        <div>
          <label className="text-sm font-medium text-gray-700">Description</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {ad.description}
          </div>
        </div>
        
        <div>
          <label className="text-sm font-medium text-gray-700">Call to Action</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {ad.call_to_action}
          </div>
        </div>
      </div>

      <div className="mt-4 pt-4 border-t border-gray-200">
        <div className="grid grid-cols-2 gap-4 text-sm">
          <div>
            <span className="text-gray-600">Predicted CPC:</span>
            <span className="ml-2 font-medium">${ad.predicted_cpc?.toFixed(2) || '0.00'}</span>
          </div>
          <div>
            <span className="text-gray-600">Predicted CVR:</span>
            <span className="ml-2 font-medium">{((ad.predicted_cvr || 0) * 100).toFixed(1)}%</span>
          </div>
          <div>
            <span className="text-gray-600">Conversions:</span>
            <span className="ml-2 font-medium">{ad.estimated_conversions || 0}</span>
          </div>
          <div>
            <span className="text-gray-600">ROI:</span>
            <span className="ml-2 font-medium">{ad.roi?.toFixed(1) || 0}%</span>
          </div>
        </div>
      </div>

      {ad.rejection_reason && (
        <div className="mt-4 p-3 bg-red-50 rounded-lg">
          <p className="text-sm text-red-800">
            <strong>Cost Filter:</strong> {ad.rejection_reason}
          </p>
        </div>
      )}
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <Brain className="h-8 w-8 text-blue-600" />
              <h1 className="ml-3 text-xl font-bold text-gray-900">Cost-Aware Ad Generator</h1>
            </div>
            <div className="text-sm text-gray-600">
              AdROI | Cost-Aware AI by Sathish B
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Input Form */}
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 mb-8">
          <h2 className="text-lg font-bold text-gray-900 mb-6">Generate Cost-Aware Ads</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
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
            
            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Keywords (comma-separated)
              </label>
              <input
                type="text"
                name="keywords"
                value={formData.keywords}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., buy now, purchase online, best price"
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
          
          <div className="mt-6 flex justify-center">
            <button
              onClick={generateCostAwareAds}
              disabled={loading || !formData.product || !formData.audience || !formData.keywords}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                  Generating Cost-Aware Ads...
                </>
              ) : (
                <>
                  <Target className="h-5 w-5 mr-2" />
                  Generate Cost-Aware Ads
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

        {/* Generated Ads */}
        {generatedAds.length > 0 && (
          <div>
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-bold text-gray-900">Generated Cost-Aware Ads</h2>
              <div className="text-sm text-gray-600">
                {generatedAds.filter(ad => ad.cost_filter_passed).length} of {generatedAds.length} passed cost filter
              </div>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {generatedAds.map((ad, index) => (
                <AdCard key={ad.ad_id || index} ad={ad} index={index} />
              ))}
            </div>
          </div>
        )}

        {/* Cost-Aware Info */}
        <div className="mt-8 bg-blue-50 rounded-xl p-6 border border-blue-200">
          <h3 className="text-lg font-bold text-blue-900 mb-4">How Cost-Aware Generation Works</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="flex items-start">
              <Brain className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">AI-Powered Generation</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Uses Gemini 1.5 Flash with SEA prompt engineering for professional ad copy
                </p>
              </div>
            </div>
            <div className="flex items-start">
              <DollarSign className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">Cost-Aware Filter</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Only ads with positive projected profit pass the cost filter
                </p>
              </div>
            </div>
            <div className="flex items-start">
              <TrendingUp className="h-6 w-6 text-blue-600 mr-3 mt-1" />
              <div>
                <h4 className="font-medium text-blue-900">Pareto Optimization</h4>
                <p className="text-sm text-blue-800 mt-1">
                  Selects ads that balance reach and cost for optimal ROI
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CostAwareAdGenerator;
