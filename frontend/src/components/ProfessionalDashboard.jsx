import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, AreaChart, Area } from 'recharts';
import { TrendingUp, DollarSign, MousePointer, Target, Award, Activity, Users, BarChart3, Eye, Zap, TrendingDown, AlertCircle, CheckCircle } from 'lucide-react';
import API_CONFIG from '../apiConfig';

function ProfessionalDashboard() {
  const [dashboardData, setDashboardData] = useState(null);
  const [liveMetrics, setLiveMetrics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [apiStatus, setApiStatus] = useState('connecting');
  const [selectedPeriod, setSelectedPeriod] = useState('7d');
  const [refreshInterval, setRefreshInterval] = useState(5000);

  useEffect(() => {
    fetchDashboardData();
    const interval = setInterval(fetchLiveMetrics, refreshInterval);
    return () => clearInterval(interval);
  }, [refreshInterval]);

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
      
      const enhancedDemoData = API_CONFIG.getEnhancedDemoData('/api/live-metrics');
      if (enhancedDemoData) {
        console.log('🎭 Using enhanced live metrics demo data:', enhancedDemoData);
        setLiveMetrics(enhancedDemoData);
      }
    }
  };

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    }).format(value);
  };

  const formatPercentage = (value) => {
    return `${(value * 100).toFixed(1)}%`;
  };

  const KPICard = ({ icon, title, value, change, changeType, color, subtitle }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow duration-300">
      <div className="flex items-center justify-between">
        <div>
          <div className="flex items-center">
            <div className={`p-3 rounded-lg ${color}`}>
              {icon}
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">{title}</p>
              <p className="text-2xl font-bold text-gray-900">{value}</p>
              {subtitle && <p className="text-xs text-gray-500 mt-1">{subtitle}</p>}
              {change !== undefined && (
                <div className="flex items-center mt-2">
                  {changeType === 'positive' ? (
                    <TrendingUp className="h-4 w-4 text-green-500" />
                  ) : (
                    <TrendingDown className="h-4 w-4 text-red-500" />
                  )}
                  <span className={`ml-1 text-sm font-medium ${
                    changeType === 'positive' ? 'text-green-500' : 'text-red-500'
                  }`}>
                    {change}
                  </span>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading Professional Dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <BarChart3 className="h-8 w-8 text-blue-600" />
              <h1 className="ml-3 text-xl font-bold text-gray-900">AdROI Analytics Dashboard</h1>
            </div>
            
            <div className="flex items-center space-x-4">
              {/* API Status */}
              <div className="flex items-center space-x-2">
                <div className={`w-3 h-3 rounded-full ${
                  apiStatus === 'connected' ? 'bg-green-500' : 
                  apiStatus === 'connecting' ? 'bg-yellow-500' : 
                  'bg-red-500'
                }`} />
                <span className="text-sm text-gray-600">
                  {apiStatus === 'connected' ? 'Connected' : 
                   apiStatus === 'connecting' ? 'Connecting...' : 
                   'Disconnected'}
                </span>
              </div>
              
              {/* Refresh Interval */}
              <select 
                value={refreshInterval} 
                onChange={(e) => setRefreshInterval(Number(e.target.value))}
                className="text-sm border border-gray-300 rounded-md px-3 py-1"
              >
                <option value={1000}>1s</option>
                <option value={5000}>5s</option>
                <option value={10000}>10s</option>
                <option value={30000}>30s</option>
              </select>
              
              {/* Period Selector */}
              <select 
                value={selectedPeriod} 
                onChange={(e) => setSelectedPeriod(e.target.value)}
                className="text-sm border border-gray-300 rounded-md px-3 py-1"
              >
                <option value="24h">Last 24 Hours</option>
                <option value="7d">Last 7 Days</option>
                <option value="30d">Last 30 Days</option>
                <option value="90d">Last 90 Days</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <KPICard
            icon={<DollarSign className="h-6 w-6 text-white" />}
            title="Total Revenue"
            value={formatCurrency(dashboardData?.historical_stats?.total_revenue || 0)}
            change="+12.5%"
            changeType="positive"
            color="bg-blue-600"
            subtitle="vs last month"
          />
          <KPICard
            icon={<TrendingUp className="h-6 w-6 text-white" />}
            title="Average ROI"
            value={formatPercentage(dashboardData?.historical_stats?.avg_roi || 0)}
            change="+3.2%"
            changeType="positive"
            color="bg-green-600"
            subtitle="vs last month"
          />
          <KPICard
            icon={<Users className="h-6 w-6 text-white" />}
            title="Active Campaigns"
            value={liveMetrics?.active_campaigns || 0}
            change="+2"
            changeType="positive"
            color="bg-purple-600"
            subtitle="vs last week"
          />
          <KPICard
            icon={<Target className="h-6 w-6 text-white" />}
            title="Conversion Rate"
            value={formatPercentage(liveMetrics?.conversions_last_hour / liveMetrics?.clicks_last_hour || 0)}
            change="+0.8%"
            changeType="positive"
            color="bg-orange-600"
            subtitle="vs last week"
          />
        </div>

        {/* Main Charts Row */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          {/* Revenue Chart */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-lg font-bold text-gray-900">Revenue & Performance</h2>
              <div className="flex items-center space-x-2">
                <button className="text-sm text-blue-600 hover:text-blue-800">Export</button>
                <button className="text-sm text-gray-600 hover:text-gray-800">Settings</button>
              </div>
            </div>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={dashboardData?.performance_chart || []}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                <XAxis dataKey="day" stroke="#6b7280" />
                <YAxis stroke="#6b7280" />
                <Tooltip 
                  contentStyle={{ 
                    backgroundColor: '#fff',
                    border: '1px solid #e5e7eb',
                    borderRadius: '8px'
                  }}
                />
                <Legend />
                <Area
                  type="monotone"
                  dataKey="revenue"
                  stackId="1"
                  stroke="#10b981"
                  fill="#10b981"
                  fillOpacity={0.6}
                />
                <Area
                  type="monotone"
                  dataKey="spend"
                  stackId="2"
                  stroke="#ef4444"
                  fill="#ef4444"
                  fillOpacity={0.6}
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>

          {/* Performance Metrics */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-6">Performance Metrics</h2>
            <div className="space-y-4">
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Click-Through Rate</span>
                <span className="text-lg font-bold text-gray-900">3.2%</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Cost Per Click</span>
                <span className="text-lg font-bold text-gray-900">${(dashboardData?.historical_stats?.avg_cpc || 0).toFixed(2)}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Quality Score</span>
                <div className="flex items-center">
                  <span className="text-lg font-bold text-gray-900 mr-2">8.5/10</span>
                  <div className="flex">
                    {[...Array(10)].map((_, i) => (
                      <div key={i} className={`w-2 h-2 rounded-sm ml-1 ${
                        i < 8 ? 'bg-green-500' : 'bg-gray-300'
                      }`} />
                    ))}
                  </div>
                </div>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">AI Confidence</span>
                <span className="text-lg font-bold text-gray-900">88%</span>
              </div>
            </div>
          </div>
        </div>

        {/* Live Activity Feed */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          {/* Live Metrics */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 lg:col-span-2">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-lg font-bold text-gray-900">Live Activity</h2>
              <div className="flex items-center text-sm text-gray-500">
                <Activity className="h-4 w-4 mr-1" />
                Last updated: {new Date(liveMetrics?.timestamp || Date.now()).toLocaleTimeString()}
              </div>
            </div>
            
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-3">
                <div className="text-sm text-gray-600">Current Hour</div>
                <div className="space-y-2">
                  <div className="flex justify-between">
                    <span className="text-sm">Revenue</span>
                    <span className="font-bold text-green-600">
                      +${liveMetrics?.current_revenue || 0}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm">Spend</span>
                    <span className="font-bold text-red-600">
                      -${liveMetrics?.current_spend || 0}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm">ROI</span>
                    <span className="font-bold text-blue-600">
                      {liveMetrics?.live_roi || 0}%
                    </span>
                  </div>
                </div>
              </div>
              
              <div className="space-y-3">
                <div className="text-sm text-gray-600">Performance</div>
                <div className="space-y-2">
                  <div className="flex justify-between">
                    <span className="text-sm">Clicks</span>
                    <span className="font-bold">{liveMetrics?.clicks_last_hour || 0}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm">Conversions</span>
                    <span className="font-bold">{liveMetrics?.conversions_last_hour || 0}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-sm">Active Campaigns</span>
                    <span className="font-bold">{liveMetrics?.active_campaigns || 0}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* AI Insights */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-lg font-bold text-gray-900">AI Insights</h2>
              <div className="flex items-center text-sm text-green-600">
                <CheckCircle className="h-4 w-4 mr-1" />
                AI Active
              </div>
            </div>
            
            <div className="space-y-4">
              <div className="p-4 bg-blue-50 rounded-lg">
                <div className="flex items-center mb-2">
                  <Zap className="h-5 w-5 text-blue-600 mr-2" />
                  <span className="font-bold text-gray-900">Optimization Suggestions</span>
                </div>
                <ul className="space-y-2 text-sm text-gray-700">
                  <li className="flex items-start">
                    <CheckCircle className="h-4 w-4 text-green-500 mr-2 mt-0.5 flex-shrink-0" />
                    <span>Increase budget by 15% for better reach</span>
                  </li>
                  <li className="flex items-start">
                    <CheckCircle className="h-4 w-4 text-green-500 mr-2 mt-0.5 flex-shrink-0" />
                    <span>Optimize keywords for higher CTR</span>
                  </li>
                  <li className="flex items-start">
                    <CheckCircle className="h-4 w-4 text-green-500 mr-2 mt-0.5 flex-shrink-0" />
                    <span>Test different ad formats for 25% improvement</span>
                  </li>
                </ul>
              </div>
              
              <div className="p-4 bg-green-50 rounded-lg">
                <div className="flex items-center mb-2">
                  <Award className="h-5 w-5 text-green-600 mr-2" />
                  <span className="font-bold text-gray-900">Performance Score</span>
                </div>
                <div className="text-center">
                  <div className="text-3xl font-bold text-gray-900">95%</div>
                  <div className="text-sm text-gray-600">Accuracy Engine</div>
                  <div className="text-xs text-gray-500 mt-1">
                    Based on (0.4 × Similarity) + (0.4 × ROI) + (0.2 × Efficiency)
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Campaign Performance Table */}
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-lg font-bold text-gray-900">Campaign Performance</h2>
            <div className="flex items-center space-x-2">
              <button className="text-sm text-blue-600 hover:text-blue-800">Export CSV</button>
              <button className="text-sm text-gray-600 hover:text-gray-800">View All</button>
            </div>
          </div>
          
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Campaign</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Revenue</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Spend</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">ROI</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center">
                      <div className="w-3 h-3 bg-green-500 rounded-full mr-3"></div>
                      Summer Sale Campaign
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">Active</span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">$2,847</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">$892</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">219%</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button className="text-blue-600 hover:text-blue-900 mr-3">Edit</button>
                    <button className="text-red-600 hover:text-red-900">Pause</button>
                  </td>
                </tr>
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center">
                      <div className="w-3 h-3 bg-blue-500 rounded-full mr-3"></div>
                      Product Launch
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-blue-100 text-blue-800">Learning</span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">$1,234</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">$567</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">118%</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button className="text-blue-600 hover:text-blue-900 mr-3">Edit</button>
                    <button className="text-green-600 hover:text-green-900">Resume</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProfessionalDashboard;
