import React, { useState } from 'react';
import { Plus, Target, DollarSign, TrendingUp, Zap, BarChart3 } from 'lucide-react';
import '../production.css';

const CompleteCampaignForm = ({ onCampaignCreated, token = "demo-token" }) => {
  const [formData, setFormData] = useState({
    name: '',
    keyword: '',
    product_price: '',
    budget: '',
    target_cvr: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8083/api/campaigns', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          ...formData,
          product_price: parseFloat(formData.product_price),
          budget: parseFloat(formData.budget),
          target_cvr: parseFloat(formData.target_cvr)
        }),
      });

      const data = await response.json();

      if (response.ok) {
        onCampaignCreated();
        setFormData({
          name: '',
          keyword: '',
          product_price: '',
          budget: '',
          target_cvr: ''
        });
      } else {
        setError(data.detail || 'Failed to create campaign');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-card p-6">
      <div className="flex items-center mb-6">
        <Plus className="w-6 h-6 text-blue-400 mr-3" />
        <h2 className="text-2xl font-bold text-white">Create Campaign</h2>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div>
          <label className="block text-gray-300 text-sm font-medium mb-2">
            Campaign Name
          </label>
          <input
            type="text"
            name="name"
            value={formData.name}
            onChange={handleChange}
            className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="Summer Sale 2024"
            required
          />
        </div>

        <div>
          <label className="block text-gray-300 text-sm font-medium mb-2">
            <Target className="inline w-4 h-4 mr-2" />
            Target Keyword
          </label>
          <input
            type="text"
            name="keyword"
            value={formData.keyword}
            onChange={handleChange}
            className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="best price shoes"
            required
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">
              <DollarSign className="inline w-4 h-4 mr-2" />
              Product Price ($)
            </label>
            <input
              type="number"
              name="product_price"
              value={formData.product_price}
              onChange={handleChange}
              step="0.01"
              min="0"
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="99.99"
              required
            />
          </div>

          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">
              <TrendingUp className="inline w-4 h-4 mr-2" />
              Budget ($)
            </label>
            <input
              type="number"
              name="budget"
              value={formData.budget}
              onChange={handleChange}
              step="0.01"
              min="0"
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="1000.00"
              required
            />
          </div>

          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">
              <BarChart3 className="inline w-4 h-4 mr-2" />
              Target CVR (%)
            </label>
            <input
              type="number"
              name="target_cvr"
              value={formData.target_cvr}
              onChange={handleChange}
              step="0.01"
              min="0"
              max="1"
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="0.05"
              required
            />
            <p className="text-xs text-gray-400 mt-1">Conversion rate (0.05 = 5%)</p>
          </div>
        </div>

        {/* Math Engine Display */}
        <div className="bg-white/5 rounded-lg p-4 border border-white/10">
          <h3 className="text-white font-semibold mb-3 flex items-center">
            <Zap className="w-5 h-5 text-yellow-400 mr-2" />
            Math Engine Preview
          </h3>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between text-gray-300">
              <span>Total Cost Formula:</span>
              <span className="text-cyan-400">Clicks × CPC</span>
            </div>
            <div className="flex justify-between text-gray-300">
              <span>Revenue Formula:</span>
              <span className="text-cyan-400">Conversions × Product Price</span>
            </div>
            <div className="flex justify-between text-gray-300">
              <span>Net Profit Formula:</span>
              <span className="text-cyan-400">Revenue - Total Cost</span>
            </div>
            <div className="flex justify-between text-gray-300">
              <span>Optimization Formula:</span>
              <span className="text-cyan-400">(CVR × Price) - CPC</span>
            </div>
          </div>
        </div>

        {error && (
          <div className="bg-red-500/20 border border-red-500/50 rounded-lg p-3">
            <p className="text-red-300 text-sm">{error}</p>
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="w-full py-3 bg-gradient-to-r from-blue-500 to-cyan-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-cyan-600 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? 'Creating Campaign...' : 'Create Campaign'}
        </button>
      </form>
    </div>
  );
};

export default CompleteCampaignForm;
