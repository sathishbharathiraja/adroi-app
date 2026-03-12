import React, { useState, useEffect } from 'react';
import { LogOut, Plus, Target, BarChart3, Users, Settings, Menu, X, Search, Play, TrendingUp, CheckCircle, AlertCircle, DollarSign, Eye, MousePointer, ShoppingCart } from 'lucide-react';
import './production.css';

const SynchronizedApp = () => {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  
  // State management
  const [user, setUser] = useState({ email: 'demo@company.com', company_name: 'Demo Company', id: 1 });
  const [campaigns, setCampaigns] = useState([]);
  const [keywords, setKeywords] = useState([]);
  const [selectedKeyword, setSelectedKeyword] = useState(null);
  const [pendingAds, setPendingAds] = useState([]);
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  
  // Form states
  const [campaignForm, setCampaignForm] = useState({
    user_id: 1,
    name: '',
    keyword: '',
    product_price: '',
    budget: '',
    target_cvr: '',
    keyword_cpc: '',
    keyword_ctr: ''
  });
  
  const [keywordForm, setKeywordForm] = useState({
    product_category: '',
    target_audience: ''
  });

  useEffect(() => {
    fetchDashboardData();
    fetchCampaigns();
    fetchKeywords();
    fetchPendingAds();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/dashboard');
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data);
      }
    } catch (err) {
      setError('Failed to fetch dashboard data');
    }
  };

  const fetchCampaigns = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/campaigns');
      if (response.ok) {
        const data = await response.json();
        setCampaigns(data);
      }
    } catch (err) {
      console.error('Failed to fetch campaigns');
    }
  };

  const fetchKeywords = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/keywords');
      if (response.ok) {
        const data = await response.json();
        setKeywords(data);
      }
    } catch (err) {
      console.error('Failed to fetch keywords');
    }
  };

  const fetchPendingAds = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/pending-ads');
      if (response.ok) {
        const data = await response.json();
        setPendingAds(data);
      }
    } catch (err) {
      console.error('Failed to fetch pending ads');
    }
  };

  const generateKeywords = async () => {
    if (!keywordForm.product_category || !keywordForm.target_audience) {
      setError('Please fill in both fields');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch(`http://localhost:8081/api/generate-keywords?product_category=${encodeURIComponent(keywordForm.product_category)}&target_audience=${encodeURIComponent(keywordForm.target_audience)}`, {
        method: 'POST'
      });

      if (response.ok) {
        const data = await response.json();
        setKeywords(prev => [...prev, ...data.keywords]);
        setKeywordForm({ product_category: '', target_audience: '' });
      } else {
        setError('Failed to generate keywords');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const selectKeyword = async (keywordId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/select-keyword/${keywordId}`, {
        method: 'POST'
      });

      if (response.ok) {
        const data = await response.json();
        setSelectedKeyword(data);
        // Auto-populate campaign form
        setCampaignForm(prev => ({
          ...prev,
          keyword: data.keyword,
          keyword_cpc: data.estimated_cpc,
          keyword_ctr: data.estimated_ctr
        }));
        setActiveTab('campaigns');
      }
    } catch (err) {
      setError('Failed to select keyword');
    }
  };

  const createCampaign = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8081/api/campaigns', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          ...campaignForm,
          product_price: parseFloat(campaignForm.product_price),
          budget: parseFloat(campaignForm.budget),
          target_cvr: parseFloat(campaignForm.target_cvr),
          keyword_cpc: parseFloat(campaignForm.keyword_cpc),
          keyword_ctr: parseFloat(campaignForm.keyword_ctr)
        })
      });

      if (response.ok) {
        const data = await response.json();
        setCampaignForm({
          user_id: 1,
          name: '',
          keyword: '',
          product_price: '',
          budget: '',
          target_cvr: '',
          keyword_cpc: '',
          keyword_ctr: ''
        });
        setSelectedKeyword(null);
        fetchCampaigns();
        fetchDashboardData();
        setActiveTab('dashboard');
      } else {
        setError('Failed to create campaign');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const generateAds = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/generate-ads/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        fetchPendingAds();
        alert('Ads generated successfully!');
      }
    } catch (err) {
      setError('Failed to generate ads');
    }
  };

  const approveAd = async (adId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/approve-ad/${adId}`, {
        method: 'POST'
      });

      if (response.ok) {
        setPendingAds(pendingAds.filter(ad => ad.ad_id !== adId));
      }
    } catch (err) {
      setError('Failed to approve ad');
    }
  };

  const rejectAd = async (adId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/reject-ad/${adId}`, {
        method: 'POST'
      });

      if (response.ok) {
        setPendingAds(pendingAds.filter(ad => ad.ad_id !== adId));
      }
    } catch (err) {
      setError('Failed to reject ad');
    }
  };

  const simulateTraffic = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/simulate-traffic/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        fetchDashboardData();
        alert('Traffic simulation completed!');
      }
    } catch (err) {
      setError('Failed to simulate traffic');
    }
  };

  const navigation = [
    { id: 'dashboard', name: 'Dashboard', icon: BarChart3 },
    { id: 'keywords', name: 'Keywords', icon: Search },
    { id: 'campaigns', name: 'Campaigns', icon: Target },
    { id: 'approval', name: 'Approval', icon: Users },
    { id: 'settings', name: 'Settings', icon: Settings },
  ];

  const getProfitColor = (profit) => {
    if (profit > 0) return 'text-green-400';
    if (profit < 0) return 'text-red-400';
    return 'text-yellow-400';
  };

  return (
    <div className="gradient-bg min-h-screen">
      {/* Sidebar */}
      <div className={`fixed inset-y-0 left-0 z-50 w-64 glass-sidebar transform transition-transform duration-300 ease-in-out ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'} lg:translate-x-0`}>
        <div className="flex flex-col h-full">
          {/* Logo */}
          <div className="p-6 border-b border-white/10">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold">AR</span>
              </div>
              <div>
                <h1 className="text-white font-bold">AdROI</h1>
                <p className="text-gray-400 text-xs">Cost-Aware AI</p>
              </div>
            </div>
          </div>

          {/* User Info */}
          <div className="p-4 border-b border-white/10">
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-gradient-to-r from-purple-500 to-pink-500 rounded-full flex items-center justify-center">
                <span className="text-white text-sm font-bold">D</span>
              </div>
              <div className="flex-1">
                <p className="text-white text-sm font-medium">{user.company_name}</p>
                <p className="text-gray-400 text-xs">{user.email}</p>
              </div>
            </div>
          </div>

          {/* Navigation */}
          <nav className="flex-1 p-4">
            <div className="space-y-2">
              {navigation.map((item) => {
                const Icon = item.icon;
                return (
                  <button
                    key={item.id}
                    onClick={() => {
                      setActiveTab(item.id);
                      setSidebarOpen(false);
                    }}
                    className={`w-full flex items-center space-x-3 px-4 py-3 rounded-lg text-left transition-all glass-button ${
                      activeTab === item.id ? 'active' : 'text-gray-300 hover:text-white'
                    }`}
                  >
                    <Icon className="w-5 h-5" />
                    <span className="font-medium">{item.name}</span>
                  </button>
                );
              })}
            </div>
          </nav>

          {/* Demo Mode */}
          <div className="p-4 border-t border-white/10">
            <button className="w-full flex items-center space-x-3 px-4 py-3 rounded-lg text-left text-gray-400 transition-all glass-button" disabled>
              <LogOut className="w-5 h-5" />
              <span className="font-medium">Demo Mode</span>
            </button>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="lg:ml-64">
        {/* Mobile Header */}
        <div className="lg:hidden p-4 flex items-center justify-between glass-card">
          <button onClick={() => setSidebarOpen(!sidebarOpen)} className="p-2 rounded-lg glass-button text-white">
            {sidebarOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
          <h1 className="text-white font-bold">AdROI | Cost-Aware AI</h1>
          <div className="w-10"></div>
        </div>

        {/* Desktop Header */}
        <div className="hidden lg:block p-6 border-b border-white/10">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-white">
                {navigation.find(nav => nav.id === activeTab)?.name || 'Dashboard'}
              </h1>
              <p className="text-gray-400">Synchronized Cost-Aware Marketing Platform - by Sathish B</p>
            </div>
            <div className="flex items-center space-x-4">
              <div className="text-right">
                <p className="text-white font-medium">{user.company_name}</p>
                <p className="text-gray-400 text-sm">{user.email}</p>
              </div>
            </div>
          </div>
        </div>

        {/* Page Content */}
        <div className="p-6">
          {error && (
            <div className="mb-6 bg-red-500/20 border border-red-500/50 rounded-lg p-4">
              <p className="text-red-300 flex items-center">
                <AlertCircle className="w-4 h-4 mr-2" />
                {error}
              </p>
            </div>
          )}

          {activeTab === 'dashboard' && (
            <div className="space-y-6">
              {dashboardData && (
                <>
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                    <div key="campaigns" className="glass-card p-6">
                      <div className="flex items-center justify-between mb-4">
                        <Target className="w-8 h-8 text-blue-400" />
                        <span className="text-2xl font-bold text-white">{dashboardData.summary.total_campaigns}</span>
                      </div>
                      <p className="text-gray-300 text-sm">Total Campaigns</p>
                    </div>

                    <div key="revenue" className="glass-card p-6">
                      <div className="flex items-center justify-between mb-4">
                        <DollarSign className="w-8 h-8 text-green-400" />
                        <span className="text-2xl font-bold text-white">${dashboardData.summary.total_revenue.toFixed(2)}</span>
                      </div>
                      <p className="text-gray-300 text-sm">Total Revenue</p>
                    </div>

                    <div key="cost" className="glass-card p-6">
                      <div className="flex items-center justify-between mb-4">
                        <TrendingUp className="w-8 h-8 text-red-400" />
                        <span className="text-2xl font-bold text-white">${dashboardData.summary.total_cost.toFixed(2)}</span>
                      </div>
                      <p className="text-gray-300 text-sm">Total Cost</p>
                    </div>

                    <div key="profit" className="glass-card p-6">
                      <div className="flex items-center justify-between mb-4">
                        <CheckCircle className="w-8 h-8 text-purple-400" />
                        <span className={`text-2xl font-bold ${getProfitColor(dashboardData.summary.total_net_profit)}`}>
                          {dashboardData.summary.profit_indicator} ${dashboardData.summary.total_net_profit.toFixed(2)}
                        </span>
                      </div>
                      <p className="text-gray-300 text-sm">Net Profit</p>
                    </div>
                  </div>

                  <div className="glass-card p-6">
                    <h3 className="text-xl font-bold text-white mb-4">Campaign Performance</h3>
                    <div className="space-y-4">
                      {dashboardData.campaigns.map((item, index) => (
                        <div key={index} className="bg-white/5 rounded-lg p-4 border border-white/10">
                          <div className="flex items-center justify-between mb-2">
                            <h4 className="text-white font-semibold">{item.campaign.name}</h4>
                            <span className={`text-sm font-medium ${getProfitColor(item.metrics.net_profit)}`}>
                              {item.metrics.profit_status}
                            </span>
                          </div>
                          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                            <div>
                              <p className="text-gray-400">Revenue</p>
                              <p className="text-white font-medium">${item.metrics.revenue.toFixed(2)}</p>
                            </div>
                            <div>
                              <p className="text-gray-400">Cost</p>
                              <p className="text-white font-medium">${item.metrics.total_cost.toFixed(2)}</p>
                            </div>
                            <div>
                              <p className="text-gray-400">Profit</p>
                              <p className={`font-medium ${getProfitColor(item.metrics.net_profit)}`}>
                                ${item.metrics.net_profit.toFixed(2)}
                              </p>
                            </div>
                            <div>
                              <button
                                onClick={() => simulateTraffic(item.campaign.id)}
                                className="bg-blue-500 hover:bg-blue-600 text-white px-3 py-1 rounded text-sm transition-colors"
                              >
                                Simulate
                              </button>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </>
              )}
            </div>
          )}

          {activeTab === 'keywords' && (
            <div className="space-y-6">
              <div className="glass-card p-6">
                <h2 className="text-2xl font-bold text-white mb-6">Keyword Generator</h2>
                
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                  <div key="category">
                    <label className="block text-gray-300 text-sm font-medium mb-2">Product Category</label>
                    <input
                      type="text"
                      value={keywordForm.product_category}
                      onChange={(e) => setKeywordForm({...keywordForm, product_category: e.target.value})}
                      className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                      placeholder="e.g., running shoes"
                    />
                  </div>
                  <div key="audience">
                    <label className="block text-gray-300 text-sm font-medium mb-2">Target Audience</label>
                    <input
                      type="text"
                      value={keywordForm.target_audience}
                      onChange={(e) => setKeywordForm({...keywordForm, target_audience: e.target.value})}
                      className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                      placeholder="e.g., athletes"
                    />
                  </div>
                </div>

                <button
                  onClick={generateKeywords}
                  disabled={loading}
                  className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
                >
                  {loading ? 'Generating...' : 'Generate Keywords'}
                </button>
              </div>

              <div className="glass-card p-6">
                <h3 className="text-xl font-bold text-white mb-4">Generated Keywords</h3>
                <div className="space-y-3">
                  {keywords.map((keyword) => (
                    <div key={keyword.id} className="bg-white/5 rounded-lg p-4 border border-white/10">
                      <div className="flex items-center justify-between mb-2">
                        <h4 className="text-white font-semibold">{keyword.keyword}</h4>
                        <button
                          onClick={() => selectKeyword(keyword.id)}
                          className="bg-green-500 hover:bg-green-600 text-white px-3 py-1 rounded text-sm transition-colors"
                        >
                          Select
                        </button>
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
                          <p className="text-gray-400">Priority</p>
                          <p className="text-white font-medium capitalize">{keyword.priority}</p>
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
            </div>
          )}

          {activeTab === 'campaigns' && (
            <div className="space-y-6">
              <div className="glass-card p-6">
                <h2 className="text-2xl font-bold text-white mb-6">Create Campaign</h2>
                
                {selectedKeyword && (
                  <div className="mb-4 p-3 bg-green-500/20 border border-green-500/50 rounded-lg">
                    <p className="text-green-300 text-sm">Selected keyword: {selectedKeyword.keyword} (CPC: ${selectedKeyword.estimated_cpc}, CTR: {(selectedKeyword.estimated_ctr * 100).toFixed(2)}%)</p>
                  </div>
                )}

                <form onSubmit={createCampaign} className="space-y-6">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div key="name">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Campaign Name</label>
                      <input
                        type="text"
                        name="name"
                        value={campaignForm.name}
                        onChange={(e) => setCampaignForm({...campaignForm, name: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="Campaign name"
                        required
                      />
                    </div>

                    <div key="keyword">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Keyword</label>
                      <input
                        type="text"
                        name="keyword"
                        value={campaignForm.keyword}
                        onChange={(e) => setCampaignForm({...campaignForm, keyword: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="Keyword"
                        required
                      />
                    </div>

                    <div key="price">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Product Price</label>
                      <input
                        type="number"
                        name="product_price"
                        value={campaignForm.product_price}
                        onChange={(e) => setCampaignForm({...campaignForm, product_price: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="99.99"
                        step="0.01"
                        required
                      />
                    </div>

                    <div key="budget">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Budget</label>
                      <input
                        type="number"
                        name="budget"
                        value={campaignForm.budget}
                        onChange={(e) => setCampaignForm({...campaignForm, budget: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="1000"
                        step="0.01"
                        required
                      />
                    </div>

                    <div key="cvr">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Target CVR</label>
                      <input
                        type="number"
                        name="target_cvr"
                        value={campaignForm.target_cvr}
                        onChange={(e) => setCampaignForm({...campaignForm, target_cvr: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="0.04"
                        step="0.001"
                        required
                      />
                    </div>

                    <div key="cpc">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Keyword CPC</label>
                      <input
                        type="number"
                        name="keyword_cpc"
                        value={campaignForm.keyword_cpc}
                        onChange={(e) => setCampaignForm({...campaignForm, keyword_cpc: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="2.75"
                        step="0.01"
                        required
                      />
                    </div>

                    <div key="ctr">
                      <label className="block text-gray-300 text-sm font-medium mb-2">Keyword CTR</label>
                      <input
                        type="number"
                        name="keyword_ctr"
                        value={campaignForm.keyword_ctr}
                        onChange={(e) => setCampaignForm({...campaignForm, keyword_ctr: e.target.value})}
                        className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="0.022"
                        step="0.001"
                        required
                      />
                    </div>
                  </div>

                  <button
                    type="submit"
                    disabled={loading}
                    className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
                  >
                    {loading ? 'Creating...' : 'Create Campaign'}
                  </button>
                </form>
              </div>

              <div className="glass-card p-6">
                <h3 className="text-xl font-bold text-white mb-4">Existing Campaigns</h3>
                <div className="space-y-3">
                  {campaigns.map((campaign) => (
                    <div key={campaign.id} className="bg-white/5 rounded-lg p-4 border border-white/10">
                      <div className="flex items-center justify-between">
                        <div>
                          <h4 className="text-white font-semibold">{campaign.name}</h4>
                          <p className="text-gray-400 text-sm">{campaign.keyword} - ${campaign.product_price}</p>
                        </div>
                        <button
                          onClick={() => generateAds(campaign.id)}
                          className="bg-blue-500 hover:bg-blue-600 text-white px-3 py-1 rounded text-sm transition-colors"
                        >
                          Generate Ads
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {activeTab === 'approval' && (
            <div className="glass-card p-6">
              <h2 className="text-2xl font-bold text-white mb-6">Ad Approval</h2>
              <div className="space-y-4">
                {pendingAds.map((ad) => (
                  <div key={ad.ad_id} className="bg-white/5 rounded-lg p-4 border border-white/10">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="text-white font-semibold">{ad.headline}</h4>
                      <span className="text-gray-400 text-sm">{ad.campaign_name}</span>
                    </div>
                    <p className="text-gray-300 text-sm mb-3">{ad.description}</p>
                    <div className="flex gap-3">
                      <button
                        onClick={() => approveAd(ad.ad_id)}
                        className="bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded text-sm transition-colors"
                      >
                        Approve
                      </button>
                      <button
                        onClick={() => rejectAd(ad.ad_id)}
                        className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded text-sm transition-colors"
                      >
                        Reject
                      </button>
                    </div>
                  </div>
                ))}
                {pendingAds.length === 0 && (
                  <p className="text-gray-400 text-center py-8">No pending ads to review</p>
                )}
              </div>
            </div>
          )}

          {activeTab === 'settings' && (
            <div className="glass-card p-8 text-center">
              <Settings className="w-16 h-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-semibold mb-2 text-white">Settings</h3>
              <p className="text-gray-400">Advanced settings available in production version</p>
            </div>
          )}
        </div>
      </div>

      {/* Mobile Sidebar Overlay */}
      {sidebarOpen && (
        <div className="fixed inset-0 bg-black/50 z-40 lg:hidden" onClick={() => setSidebarOpen(false)} />
      )}
    </div>
  );
};

export default SynchronizedApp;
