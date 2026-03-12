import React, { useState, useEffect } from 'react';
import { TrendingUp, TrendingDown, DollarSign, Target, Zap, BarChart3, Play, Trophy, AlertCircle, CheckCircle, XCircle } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import '../production.css';

const CompleteDashboard = ({ token = "demo-token" }) => {
  const [dashboardData, setDashboardData] = useState(null);
  const [campaigns, setCampaigns] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8083/api/dashboard');
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data);
        setCampaigns(data.campaigns || []);
      }
    } catch (err) {
      setError('Failed to fetch dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const runSimulation = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8083/api/simulate-traffic/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        fetchDashboardData(); // Refresh data
        alert('Traffic simulation completed successfully!');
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
          <p className="text-gray-300">Complete Dashboard with Real Analytics - by Sathish B</p>
        </div>

        {/* Summary Cards */}
        {dashboardData && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Target className="w-8 h-8 text-blue-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.summary.total_campaigns}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Campaigns</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <DollarSign className="w-8 h-8 text-green-400" />
                <span className="text-2xl font-bold text-white">${dashboardData.summary.total_cost.toFixed(2)}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Cost</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <TrendingUp className="w-8 h-8 text-cyan-400" />
                <span className="text-2xl font-bold text-white">${dashboardData.summary.total_revenue.toFixed(2)}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Revenue</p>
            </div>

            <div className={`glass-card p-6 ${dashboardData.summary.profit_status === 'PROFIT' ? 'border-green-500/50' : dashboardData.summary.profit_status === 'LOSS' ? 'border-red-500/50' : 'border-yellow-500/50'}`}>
              <div className="flex items-center justify-between mb-4">
                {dashboardData.summary.profit_status === 'PROFIT' ? (
                  <CheckCircle className="w-8 h-8 text-green-400" />
                ) : dashboardData.summary.profit_status === 'LOSS' ? (
                  <XCircle className="w-8 h-8 text-red-400" />
                ) : (
                  <AlertCircle className="w-8 h-8 text-yellow-400" />
                )}
                <span className={`text-2xl font-bold ${dashboardData.summary.profit_status === 'PROFIT' ? 'text-green-400' : dashboardData.summary.profit_status === 'LOSS' ? 'text-red-400' : 'text-yellow-400'}`}>
                  {dashboardData.summary.profit_indicator} ${dashboardData.summary.total_net_profit.toFixed(2)}
                </span>
              </div>
              <p className="text-gray-300 text-sm">Net Profit ({dashboardData.summary.profit_status})</p>
            </div>
          </div>
        )}

        {/* Profit vs Loss Trend Chart */}
        {dashboardData && dashboardData.profit_trend && dashboardData.profit_trend.length > 0 && (
          <div className="glass-card p-6 mb-8">
            <h2 className="text-2xl font-bold text-white mb-6">Profit vs Loss Trend</h2>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={dashboardData.profit_trend}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                <XAxis 
                  dataKey="date" 
                  stroke="#9ca3af"
                  tick={{ fill: '#9ca3af' }}
                />
                <YAxis 
                  stroke="#9ca3af"
                  tick={{ fill: '#9ca3af' }}
                />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: 'rgba(0,0,0,0.8)', 
                    border: '1px solid rgba(255,255,255,0.2)',
                    borderRadius: '8px'
                  }}
                  labelStyle={{ color: '#fff' }}
                />
                <Legend />
                <Line 
                  type="monotone" 
                  dataKey="net_profit" 
                  stroke="#22c55e" 
                  strokeWidth={2}
                  dot={{ fill: '#22c55e', r: 4 }}
                  name="Net Profit"
                />
                <Line 
                  type="monotone" 
                  dataKey="revenue" 
                  stroke="#3b82f6" 
                  strokeWidth={2}
                  dot={{ fill: '#3b82f6', r: 4 }}
                  name="Revenue"
                />
                <Line 
                  type="monotone" 
                  dataKey="cost" 
                  stroke="#ef4444" 
                  strokeWidth={2}
                  dot={{ fill: '#ef4444', r: 4 }}
                  name="Cost"
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Campaigns Table with Profit/Loss Indicators */}
        <div className="glass-card p-6">
          <h2 className="text-2xl font-bold text-white mb-6">Campaigns Performance</h2>
          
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
                    <th className="text-left py-3 px-4 text-gray-300">Product Price</th>
                    <th className="text-left py-3 px-4 text-gray-300">Budget</th>
                    <th className="text-left py-3 px-4 text-gray-300">Revenue</th>
                    <th className="text-left py-3 px-4 text-gray-300">Cost</th>
                    <th className="text-left py-3 px-4 text-gray-300">Net Profit</th>
                    <th className="text-left py-3 px-4 text-gray-300">Status</th>
                    <th className="text-left py-3 px-4 text-gray-300">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {campaigns.map((campaign) => (
                    <tr key={campaign.campaign.id} className="border-b border-white/10 hover:bg-white/5 transition-colors">
                      <td className="py-3 px-4 text-white font-medium">{campaign.campaign.name}</td>
                      <td className="py-3 px-4 text-gray-300">{campaign.campaign.keyword}</td>
                      <td className="py-3 px-4 text-gray-300">${campaign.campaign.product_price.toFixed(2)}</td>
                      <td className="py-3 px-4 text-gray-300">${campaign.campaign.budget.toFixed(2)}</td>
                      <td className="py-3 px-4 text-gray-300">${campaign.total_revenue.toFixed(2)}</td>
                      <td className="py-3 px-4 text-gray-300">${campaign.total_cost.toFixed(2)}</td>
                      <td className="py-3 px-4">
                        <div className="flex items-center gap-2">
                          <span className={`font-bold ${campaign.profit_status === 'PROFIT' ? 'text-green-400' : campaign.profit_status === 'LOSS' ? 'text-red-400' : 'text-yellow-400'}`}>
                            {campaign.profit_indicator}
                          </span>
                          <span className={`${campaign.profit_status === 'PROFIT' ? 'text-green-400' : campaign.profit_status === 'LOSS' ? 'text-red-400' : 'text-yellow-400'}`}>
                            ${campaign.net_profit.toFixed(2)}
                          </span>
                        </div>
                      </td>
                      <td className="py-3 px-4">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                          campaign.campaign.status === 'active' 
                            ? 'bg-green-500/20 text-green-400' 
                            : campaign.campaign.status === 'paused'
                            ? 'bg-yellow-500/20 text-yellow-400'
                            : 'bg-gray-500/20 text-gray-400'
                        }`}>
                          {campaign.campaign.status}
                        </span>
                      </td>
                      <td className="py-3 px-4">
                        <button
                          onClick={() => runSimulation(campaign.campaign.id)}
                          className="bg-blue-500 hover:bg-blue-600 text-white px-3 py-1 rounded-lg text-sm flex items-center gap-2 transition-colors"
                        >
                          <Play className="w-4 h-4" />
                          Simulate Traffic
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

export default CompleteDashboard;
