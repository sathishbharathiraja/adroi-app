import React, { useState, useEffect } from 'react';
import { TrendingUp, TrendingDown, DollarSign, Target, Zap, BarChart3, Play, Trophy, AlertCircle, CheckCircle, XCircle, Users, Eye, MousePointer, ShoppingCart } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, AreaChart, Area } from 'recharts';
import '../production.css';

const RealTimeDashboard = ({ token = "demo-token" }) => {
  const [dashboardData, setDashboardData] = useState(null);
  const [realTimeData, setRealTimeData] = useState(null);
  const [selectedCampaign, setSelectedCampaign] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
    // Set up real-time updates
    const interval = setInterval(() => {
      if (selectedCampaign) {
        fetchRealTimeData(selectedCampaign);
      }
    }, 5000); // Update every 5 seconds

    return () => clearInterval(interval);
  }, [selectedCampaign]);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8085/api/dashboard');
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data);
      }
    } catch (err) {
      setError('Failed to fetch dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const fetchRealTimeData = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8085/api/real-time/${campaignId}`);
      if (response.ok) {
        const data = await response.json();
        setRealTimeData(data);
      }
    } catch (err) {
      console.error('Failed to fetch real-time data');
    }
  };

  const trackDemoEvent = async (campaignId, adId, eventType) => {
    try {
      await fetch(`http://localhost:8085/api/track/${campaignId}/${adId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          event_type: eventType,
          user_id: `demo_user_${Date.now()}`
        })
      });
      
      // Refresh real-time data
      if (selectedCampaign) {
        fetchRealTimeData(selectedCampaign);
      }
    } catch (err) {
      console.error('Failed to track event');
    }
  };

  if (loading) {
    return (
      <div className="gradient-bg flex items-center justify-center">
        <div className="text-white text-xl">Loading real-time dashboard...</div>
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
          <h1 className="text-4xl font-bold text-white mb-2">AdROI | Real-Time Analytics</h1>
          <p className="text-gray-300">Live User Tracking & ROAS Simulation - by Sathish B</p>
        </div>

        {/* Real-Time Summary Cards */}
        {dashboardData && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Eye className="w-8 h-8 text-blue-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.summary.real_time_metrics.total_impressions}</span>
              </div>
              <p className="text-gray-300 text-sm">Live Impressions</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <MousePointer className="w-8 h-8 text-green-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.summary.real_time_metrics.total_clicks}</span>
              </div>
              <p className="text-gray-300 text-sm">Live Clicks</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <ShoppingCart className="w-8 h-8 text-purple-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.summary.real_time_metrics.total_conversions}</span>
              </div>
              <p className="text-gray-300 text-sm">Live Conversions</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Trophy className="w-8 h-8 text-yellow-400" />
                <span className="text-2xl font-bold text-white">{dashboardData.summary.avg_roas.toFixed(2)}x</span>
              </div>
              <p className="text-gray-300 text-sm">Average ROAS</p>
            </div>
          </div>
        )}

        {/* Campaign Selection */}
        <div className="glass-card p-6 mb-8">
          <h2 className="text-2xl font-bold text-white mb-4">Select Campaign for Real-Time Tracking</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {dashboardData?.campaigns?.map((campaign) => (
              <button
                key={campaign.id}
                onClick={() => {
                  setSelectedCampaign(campaign.id);
                  fetchRealTimeData(campaign.id);
                }}
                className={`p-4 rounded-lg border transition-all ${
                  selectedCampaign === campaign.id
                    ? 'border-blue-500 bg-blue-500/20'
                    : 'border-white/20 bg-white/5 hover:bg-white/10'
                }`}
              >
                <h3 className="text-white font-semibold">{campaign.name}</h3>
                <p className="text-gray-400 text-sm">{campaign.keyword}</p>
                <p className="text-gray-400 text-xs">Target ROAS: {campaign.target_roas}x</p>
              </button>
            ))}
          </div>
        </div>

        {/* Real-Time Tracking */}
        {selectedCampaign && realTimeData && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
            <div className="glass-card p-6">
              <h3 className="text-xl font-bold text-white mb-4">Current Hour Activity</h3>
              <div className="space-y-4">
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Impressions</span>
                  <span className="text-white font-bold">{realTimeData.current_hour.impressions}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Clicks</span>
                  <span className="text-white font-bold">{realTimeData.current_hour.clicks}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Conversions</span>
                  <span className="text-white font-bold">{realTimeData.current_hour.conversions}</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Live CTR</span>
                  <span className="text-green-400 font-bold">{(realTimeData.current_hour.ctr * 100).toFixed(2)}%</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Live CVR</span>
                  <span className="text-purple-400 font-bold">{(realTimeData.current_hour.cvr * 100).toFixed(2)}%</span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-gray-300">Active Users</span>
                  <span className="text-blue-400 font-bold">{realTimeData.current_hour.active_users}</span>
                </div>
              </div>
            </div>

            <div className="glass-card p-6">
              <h3 className="text-xl font-bold text-white mb-4">Demo Event Tracking</h3>
              <div className="space-y-3">
                <button
                  onClick={() => trackDemoEvent(selectedCampaign, 1, 'impression')}
                  className="w-full bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded-lg flex items-center justify-center gap-2 transition-colors"
                >
                  <Eye className="w-4 h-4" />
                  Track Impression
                </button>
                <button
                  onClick={() => trackDemoEvent(selectedCampaign, 1, 'click')}
                  className="w-full bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded-lg flex items-center justify-center gap-2 transition-colors"
                >
                  <MousePointer className="w-4 h-4" />
                  Track Click
                </button>
                <button
                  onClick={() => trackDemoEvent(selectedCampaign, 1, 'conversion')}
                  className="w-full bg-purple-500 hover:bg-purple-600 text-white px-4 py-2 rounded-lg flex items-center justify-center gap-2 transition-colors"
                >
                  <ShoppingCart className="w-4 h-4" />
                  Track Conversion
                </button>
              </div>
              <p className="text-gray-400 text-sm mt-4">
                Click to simulate real user events and see live tracking
              </p>
            </div>
          </div>
        )}

        {/* Profit Summary */}
        {dashboardData && (
          <div className="glass-card p-6">
            <h3 className="text-2xl font-bold text-white mb-6">Overall Performance</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <div>
                <p className="text-gray-400 text-sm mb-2">Total Revenue</p>
                <p className="text-2xl font-bold text-green-400">${dashboardData.summary.total_revenue.toFixed(2)}</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-2">Total Cost</p>
                <p className="text-2xl font-bold text-red-400">${dashboardData.summary.total_cost.toFixed(2)}</p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-2">Net Profit</p>
                <p className={`text-2xl font-bold ${dashboardData.summary.profit_status === 'PROFIT' ? 'text-green-400' : dashboardData.summary.profit_status === 'LOSS' ? 'text-red-400' : 'text-yellow-400'}`}>
                  {dashboardData.summary.profit_indicator} ${dashboardData.summary.total_net_profit.toFixed(2)}
                </p>
              </div>
              <div>
                <p className="text-gray-400 text-sm mb-2">Average ROAS</p>
                <p className="text-2xl font-bold text-purple-400">{dashboardData.summary.avg_roas.toFixed(2)}x</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default RealTimeDashboard;
