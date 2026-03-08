import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { TrendingUp, DollarSign, MousePointer, Target, Award } from 'lucide-react';
import API_CONFIG from '../apiConfig';

function Dashboard() {
  const [dashboardData, setDashboardData] = useState(null);
  const [liveMetrics, setLiveMetrics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [apiStatus, setApiStatus] = useState('connecting');
  
  useEffect(() => {
    fetchDashboardData();
    const interval = setInterval(fetchLiveMetrics, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchDashboardData = async () => {
    try {
      console.log('=== FETCHING DASHBOARD DATA ===');
      setApiStatus('connecting');
      
      const data = await API_CONFIG.fetchWithFallback('/api/dashboard');
      console.log('Dashboard data received successfully:', data);
      
      setDashboardData(data);
      setApiStatus('connected');
      setLoading(false);
    } catch (error) {
      console.error('=== DASHBOARD FETCH FAILED ===', error);
      setApiStatus('failed');
      setLoading(false);
      
      // Use enhanced demo data for browser preview
      const enhancedDemoData = API_CONFIG.getEnhancedDemoData('/api/dashboard');
      if (enhancedDemoData) {
        console.log('🎭 Using enhanced dashboard demo data:', enhancedDemoData);
        setDashboardData(enhancedDemoData);
      }
    }
  };

  const fetchLiveMetrics = async () => {
    try {
      console.log('=== FETCHING LIVE METRICS ===');
      
      const data = await API_CONFIG.fetchWithFallback('/api/live-metrics');
      console.log('Live metrics received successfully:', data);
      
      setLiveMetrics(data);
      setApiStatus('connected');
    } catch (error) {
      console.error('=== LIVE METRICS FETCH FAILED ===', error);
      
      // Use enhanced demo data for browser preview
      const enhancedDemoData = API_CONFIG.getEnhancedDemoData('/api/live-metrics');
      if (enhancedDemoData) {
        console.log('🎭 Using enhanced live metrics demo data:', enhancedDemoData);
        setLiveMetrics(enhancedDemoData);
      }
    }
  };

  const calculateROI = (revenue, spend) => {
    if (spend === 0) return 0;
    return ((revenue - spend) / spend * 100).toFixed(2);
  };
  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-2xl animate-pulse">Loading Dashboard...</div>
      </div>
    );
  }
  return (
    <div className="space-y-6">
      {/* API Status Indicator */}
      <div className={`glass-card p-4 border ${
        apiStatus === 'connected' ? 'border-green-500/50' : 
        apiStatus === 'connecting' ? 'border-yellow-500/50' : 
        'border-red-500/50'
      }`}>
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <div className={`w-3 h-3 rounded-full ${
              apiStatus === 'connected' ? 'bg-green-500 animate-pulse' : 
              apiStatus === 'connecting' ? 'bg-yellow-500 animate-pulse' : 
              'bg-red-500'
            }`} />
            <span className="text-sm">
              {apiStatus === 'connected' ? 'API Connected' : 
               apiStatus === 'connecting' ? 'Connecting to API...' : 
               'API Disconnected - Using Demo Data'}
            </span>
          </div>
          {apiStatus === 'failed' && (
            <button 
              onClick={fetchDashboardData}
              className="text-xs glass-button px-3 py-1"
            >
              Retry
            </button>
          )}
        </div>
      </div>

      {/* Accuracy Score */}
      <div className="glass-card p-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold mb-2">95% Accuracy Engine</h2>
            <div className="text-sm text-gray-400 mb-4">
              Score = (0.4 × Similarity) + (0.4 × ROI) + (0.2 × Efficiency)
            </div>
          </div>
          <div className="text-5xl font-bold gradient-text">
            {(dashboardData?.accuracy_score * 100 || 0).toFixed(1)}%
          </div>
        </div>
      </div>
      {/* Key Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard
          icon={<DollarSign />}
          title="Total Revenue"
          value={`$${dashboardData?.historical_stats?.total_revenue || 0}`}
          color="text-green-400"
        />
        <MetricCard
          icon={<TrendingUp />}
          title="Average ROI"
          value={`${dashboardData?.historical_stats?.avg_roi || 0}%`}
          color="text-blue-400"
        />
        <MetricCard
          icon={<MousePointer />}
          title="Average CPC"
          value={`$${dashboardData?.historical_stats?.avg_cpc || 0}`}
          color="text-purple-400"
        />
        <MetricCard
          icon={<Target />}
          title="Active Campaigns"
          value={liveMetrics?.active_campaigns || 0}
          color="text-orange-400"
        />
      </div>
      {/* Live Performance Chart */}
      <div className="glass-card p-6">
        <h3 className="text-xl font-bold mb-4">Revenue vs Spend Performance</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={dashboardData?.performance_chart || []}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="day" stroke="#9CA3AF" />
            <YAxis stroke="#9CA3AF" />
            <Tooltip
              contentStyle={{
                background: 'rgba(17, 24, 39, 0.9)',
                border: '1px solid rgba(75, 85, 99, 0.5)',
                borderRadius: '8px'
              }}
            />
            <Legend />
            <Line
              type="monotone"
              dataKey="revenue"
              stroke="#10B981"
              strokeWidth={2}
              dot={{ fill: '#10B981' }}
              name="Revenue"
            />
            <Line
              type="monotone"
              dataKey="spend"
              stroke="#EF4444"
              strokeWidth={2}
              dot={{ fill: '#EF4444' }}
              name="Spend"
            />
            <Line
              type="monotone"
              dataKey="roi"
              stroke="#8B5CF6"
              strokeWidth={2}
              dot={{ fill: '#8B5CF6' }}
              name="ROI %"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
      {/* Live Metrics Table */}
      <div className="glass-card p-6">
        <h3 className="text-xl font-bold mb-4">Live Performance Metrics</h3>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-white/10">
                <th className="text-left p-3">Metric</th>
                <th className="text-right p-3">Current Hour</th>
                <th className="text-right p-3">Live ROI</th>
              </tr>
            </thead>
            <tbody>
              <tr className="border-b border-white/10">
                <td className="p-3">Revenue</td>
                <td className="text-right p-3 text-green-400">
                  ${liveMetrics?.current_revenue || 0}
                </td>
                <td className="text-right p-3 font-bold" rowSpan="2">
                  <div className="text-2xl gradient-text">
                    {liveMetrics?.live_roi || 0}%
                  </div>
                  <div className="text-xs text-gray-400">
                    ROI = (Revenue - Spend) / Spend × 100
                  </div>
                </td>
              </tr>
              <tr className="border-b border-white/5">
                <td className="p-3">Spend</td>
                <td className="text-right p-3 text-red-400">
                  ${liveMetrics?.current_spend || 0}
                </td>
              </tr>
              <tr className="border-b border-white/5">
                <td className="p-3">Clicks</td>
                <td className="text-right p-3">{liveMetrics?.clicks_last_hour || 0}</td>
                <td className="text-right p-3 text-sm text-gray-400">
                  Best Keyword: {dashboardData?.historical_stats?.best_keyword || 'N/A'}
                </td>
              </tr>
              <tr>
                <td className="p-3">Conversions</td>
                <td className="text-right p-3">{liveMetrics?.conversions_last_hour || 0}</td>
                <td className="text-right p-3 text-sm text-gray-400">
                  Updated: {new Date(liveMetrics?.timestamp || Date.now()).toLocaleTimeString()}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
function MetricCard({ icon, title, value, color }) {
  return (
    <div className="glass-card p-4">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-gray-400">{title}</p>
          <p className={`text-2xl font-bold ${color}`}>{value}</p>
        </div>
        <div className={`${color} opacity-50`}>
          {React.cloneElement(icon, { size: 32 })}
        </div>
      </div>
    </div>
  );
}
export default Dashboard;
