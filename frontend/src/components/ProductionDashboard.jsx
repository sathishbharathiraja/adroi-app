import React, { useState, useEffect } from 'react';
import { TrendingUp, TrendingDown, DollarSign, Target, Zap, BarChart3, Play, Trophy, AlertCircle } from 'lucide-react';
import '../production.css';

const ProductionDashboard = ({ token = "demo-token" }) => {
  const [dashboardData, setDashboardData] = useState(null);
  const [campaigns, setCampaigns] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
    fetchCampaigns();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/dashboard');
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data.summary);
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
      setError('Failed to fetch campaigns');
    } finally {
      setLoading(false);
    }
  };

  const runSimulation = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8081/api/run-simulation/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        fetchDashboardData(); // Refresh data
        alert('Simulation completed successfully!');
      }
    } catch (err) {
      alert('Failed to run simulation');
    }
  };

  if (loading) {
    return (
      <div className="gradient-bg flex items-center justify-center">
        <div className="text-white text-xl">Loading dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="gradient-bg flex items-center justify-center">
        <div className="glass-card p-8 text-center">
          <AlertCircle className="w-12 h-12 text-red-400 mx-auto mb-4" />
          <p className="text-red-300">{error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="gradient-bg p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">AdROI | Cost-Aware AI</h1>
          <p className="text-gray-300">Production Dashboard - by Sathish B</p>
        </div>

        {/* Summary Cards */}
        {dashboardData && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Target className="w-8 h-8 text-blue-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.total_campaigns}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Campaigns</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <DollarSign className="w-8 h-8 text-green-400" />
                <span className="text-2xl font-bold text-white">${dashboardData.total_cost.toFixed(2)}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Cost</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <TrendingUp className="w-8 h-8 text-cyan-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.avg_ctr.toFixed(3)}</span>
              </div>
              <p className="text-gray-300 text-sm">Avg CTR</p>
            </div>

            <div className={`glass-card p-6 ${dashboardData.profit_status === 'PROFIT' ? 'border-green-500/50' : dashboardData.profit_status === 'LOSS' ? 'border-red-500/50' : 'border-yellow-500/50'}`}>
              <div className="flex items-center justify-between mb-4">
                {dashboardData.profit_status === 'PROFIT' ? (
                  <TrendingUp className="w-8 h-8 text-green-400" />
                ) : dashboardData.profit_status === 'LOSS' ? (
                  <TrendingDown className="w-8 h-8 text-red-400" />
                ) : (
                  <BarChart3 className="w-8 h-8 text-yellow-400" />
                )}
                <span className={`text-2xl font-bold ${dashboardData.profit_status === 'PROFIT' ? 'text-green-400' : dashboardData.profit_status === 'LOSS' ? 'text-red-400' : 'text-yellow-400'}`}>
                  ${dashboardData.net_profit.toFixed(2)}
                </span>
              </div>
              <p className="text-gray-300 text-sm">Net Profit ({dashboardData.profit_status})</p>
            </div>
          </div>
        )}

        {/* Campaigns Table */}
        <div className="glass-card p-6">
          <h2 className="text-2xl font-bold text-white mb-6">Campaigns</h2>
          
          {campaigns.length === 0 ? (
            <div className="text-center py-12">
              <Target className="w-16 h-16 text-gray-400 mx-auto mb-4" />
              <p className="text-gray-400">No campaigns yet. Create your first campaign!</p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-white/20">
                    <th className="text-left py-3 px-4 text-gray-300">Campaign</th>
                    <th className="text-left py-3 px-4 text-gray-300">Keyword</th>
                    <th className="text-left py-3 px-4 text-gray-300">Budget</th>
                    <th className="text-left py-3 px-4 text-gray-300">Target CVR</th>
                    <th className="text-left py-3 px-4 text-gray-300">Status</th>
                    <th className="text-left py-3 px-4 text-gray-300">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {campaigns.map((campaign) => (
                    <tr key={campaign.id} className="border-b border-white/10 hover:bg-white/5 transition-colors">
                      <td className="py-3 px-4 text-white font-medium">{campaign.name}</td>
                      <td className="py-3 px-4 text-gray-300">{campaign.keyword}</td>
                      <td className="py-3 px-4 text-gray-300">${campaign.budget.toFixed(2)}</td>
                      <td className="py-3 px-4 text-gray-300">{(campaign.target_cvr * 100).toFixed(2)}%</td>
                      <td className="py-3 px-4">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                          campaign.status === 'active' 
                            ? 'bg-green-500/20 text-green-400' 
                            : campaign.status === 'paused'
                            ? 'bg-yellow-500/20 text-yellow-400'
                            : 'bg-gray-500/20 text-gray-400'
                        }`}>
                          {campaign.status}
                        </span>
                      </td>
                      <td className="py-3 px-4">
                        <button
                          onClick={() => runSimulation(campaign.id)}
                          className="bg-blue-500 hover:bg-blue-600 text-white px-3 py-1 rounded-lg text-sm flex items-center gap-2 transition-colors"
                        >
                          <Play className="w-4 h-4" />
                          Run Simulation
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ProductionDashboard;
