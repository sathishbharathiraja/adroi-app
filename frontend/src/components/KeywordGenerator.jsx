import React, { useState } from 'react';
import { Search, Target, DollarSign, Users, MapPin, TrendingUp, AlertCircle, CheckCircle } from 'lucide-react';
import '../production.css';

const KeywordGenerator = ({ token = "demo-token" }) => {
  const [requirements, setRequirements] = useState({
    requirement_id: '',
    product_category: '',
    target_audience: '',
    budget_range: '',
    geographic_target: '',
    campaign_goal: ''
  });
  const [generatedKeywords, setGeneratedKeywords] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setRequirements({
      ...requirements,
      [e.target.name]: e.target.value
    });
  };

  const generateKeywords = async () => {
    if (!requirements.product_category || !requirements.target_audience || !requirements.campaign_goal) {
      setError('Please fill in all required fields');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8085/api/generate-keywords', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...requirements,
          requirement_id: `REQ_${Date.now()}`
        })
      });

      if (response.ok) {
        const data = await response.json();
        setGeneratedKeywords(data);
      } else {
        setError('Failed to generate keywords');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high': return 'text-green-400 bg-green-500/20';
      case 'medium': return 'text-yellow-400 bg-yellow-500/20';
      case 'low': return 'text-red-400 bg-red-500/20';
      default: return 'text-gray-400 bg-gray-500/20';
    }
  };

  return (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <div className="flex items-center mb-6">
          <Search className="w-6 h-6 text-blue-400 mr-3" />
          <h2 className="text-2xl font-bold text-white">AI Keyword Generator</h2>
        </div>

        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">
                <Target className="inline w-4 h-4 mr-2" />
                Product Category *
              </label>
              <input
                type="text"
                name="product_category"
                value={requirements.product_category}
                onChange={handleChange}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., running shoes, software, insurance"
              />
            </div>

            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">
                <Users className="inline w-4 h-4 mr-2" />
                Target Audience *
              </label>
              <input
                type="text"
                name="target_audience"
                value={requirements.target_audience}
                onChange={handleChange}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., young adults, businesses, athletes"
              />
            </div>

            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">
                <DollarSign className="inline w-4 h-4 mr-2" />
                Budget Range
              </label>
              <select
                name="budget_range"
                value={requirements.budget_range}
                onChange={handleChange}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="">Select budget range</option>
                <option value="0-1000">$0 - $1,000</option>
                <option value="1000-5000">$1,000 - $5,000</option>
                <option value="5000-10000">$5,000 - $10,000</option>
                <option value="10000+">$10,000+</option>
              </select>
            </div>

            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">
                <MapPin className="inline w-4 h-4 mr-2" />
                Geographic Target
              </label>
              <input
                type="text"
                name="geographic_target"
                value={requirements.geographic_target}
                onChange={handleChange}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., New York, USA, Global"
              />
            </div>
          </div>

          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">
              <TrendingUp className="inline w-4 h-4 mr-2" />
              Campaign Goal *
            </label>
            <select
              name="campaign_goal"
              value={requirements.campaign_goal}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Select campaign goal</option>
              <option value="sales">Direct Sales</option>
              <option value="leads">Lead Generation</option>
              <option value="awareness">Brand Awareness</option>
              <option value="traffic">Website Traffic</option>
              <option value="engagement">User Engagement</option>
            </select>
          </div>

          {error && (
            <div className="bg-red-500/20 border border-red-500/50 rounded-lg p-3">
              <p className="text-red-300 text-sm flex items-center">
                <AlertCircle className="w-4 h-4 mr-2" />
                {error}
              </p>
            </div>
          )}

          <button
            onClick={generateKeywords}
            disabled={loading}
            className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? 'Generating Keywords...' : 'Generate Keywords'}
          </button>
        </div>
      </div>

      {generatedKeywords && (
        <div className="glass-card p-6">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-white">Generated Keywords</h3>
            <div className="flex gap-4">
              <div className="text-center">
                <p className="text-green-400 font-bold">{generatedKeywords.high_priority}</p>
                <p className="text-gray-400 text-xs">High Priority</p>
              </div>
              <div className="text-center">
                <p className="text-yellow-400 font-bold">{generatedKeywords.medium_priority}</p>
                <p className="text-gray-400 text-xs">Medium Priority</p>
              </div>
              <div className="text-center">
                <p className="text-red-400 font-bold">{generatedKeywords.low_priority}</p>
                <p className="text-gray-400 text-xs">Low Priority</p>
              </div>
            </div>
          </div>

          <div className="space-y-3">
            {generatedKeywords.generated_keywords.map((keyword, index) => (
              <div key={index} className="bg-white/5 rounded-lg p-4 border border-white/10">
                <div className="flex items-center justify-between mb-2">
                  <h4 className="text-white font-semibold">{keyword.keyword}</h4>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getPriorityColor(keyword.priority)}`}>
                    {keyword.priority.toUpperCase()}
                  </span>
                </div>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <p className="text-gray-400">CPC</p>
                    <p className="text-white font-medium">${keyword.estimated_cpc}</p>
                  </div>
                  <div>
                    <p className="text-gray-400">CTR</p>
                    <p className="text-white font-medium">{(keyword.estimated_ctr * 100).toFixed(2)}%</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Competition</p>
                    <p className="text-white font-medium">{keyword.competition_score}</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Relevance</p>
                    <p className="text-white font-medium">{keyword.relevance_score}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default KeywordGenerator;
