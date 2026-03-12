import React, { useState, useEffect } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';
import { TrendingUp, DollarSign, Target, Brain, Users, BarChart3, AlertCircle, CheckCircle, Zap, Award } from 'lucide-react';

const CostAwareDashboard = () => {
  const [systemStatus, setSystemStatus] = useState(null);
  const [analytics, setAnalytics] = useState(null);
  const [insights, setInsights] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSystemData();
    const interval = setInterval(fetchSystemData, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchSystemData = async () => {
    try {
      const [statusRes, analyticsRes, insightsRes] = await Promise.all([
        fetch('http://localhost:8081/api/system-status'),
        fetch('http://localhost:8081/api/analytics-dashboard'),
        fetch('http://localhost:8081/api/learning-loop-insights')
      ]);

      const status = await statusRes.json();
      const analyticsData = await analyticsRes.json();
      const insightsData = await insightsRes.json();

      setSystemStatus(status);
      setAnalytics(analyticsData);
      setInsights(insightsData);
      setLoading(false);
    } catch (error) {
      console.error('Failed to fetch system data:', error);
      setLoading(false);
    }
  };

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
    }).format(value);
  };

  const formatPercentage = (value) => {
    return `${(value * 100).toFixed(1)}%`;
  };

  const MetricCard = ({ icon, title, value, subtitle, color, trend }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow">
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
              {trend && (
                <div className="flex items-center mt-2">
                  <TrendingUp className="h-4 w-4 text-green-500" />
                  <span className="ml-1 text-sm text-green-500">{trend}</span>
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
          <p className="mt-4 text-gray-600">Loading Cost-Aware AI Dashboard...</p>
        </div>
      </div>
    );
  }

  const businessImpactData = analytics?.business_impact ? [
    { name: 'Cost-Aware Ads', revenue: analytics.business_impact.cost_aware_ads.revenue, count: analytics.business_impact.cost_aware_ads.count },
    { name: 'Engagement-Only Ads', revenue: analytics.business_impact.engagement_only_ads.revenue, count: analytics.business_impact.engagement_only_ads.count }
  ] : [];

  const accuracyData = analytics?.prediction_accuracy ? [
    { metric: 'CPC Accuracy', value: (1 - analytics.prediction_accuracy.cpc_mape) * 100 },
    { metric: 'CVR Accuracy', value: (1 - analytics.prediction_accuracy.cvr_mape) * 100 },
    { metric: 'Overall Accuracy', value: analytics.prediction_accuracy.overall_accuracy * 100 }
  ] : [];

  const COLORS = ['#10b981', '#ef4444', '#3b82f6', '#f59e0b'];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <Brain className="h-8 w-8 text-blue-600" />
              <h1 className="ml-3 text-xl font-bold text-gray-900">AdROI | Cost-Aware AI</h1>
              <span className="ml-2 px-2 py-1 text-xs bg-green-100 text-green-800 rounded-full">
                System Active
              </span>
            </div>
            <div className="text-sm text-gray-600">
              Author: Sathish B | Cost-Aware Human-in-the-Loop LLM System
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* System Status */}
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 mb-8">
          <h2 className="text-lg font-bold text-gray-900 mb-4">System Status</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {systemStatus?.modules && Object.entries(systemStatus.modules).map(([module, status]) => (
              <div key={module} className="flex items-center">
                {status === 'active' ? (
                  <CheckCircle className="h-5 w-5 text-green-500 mr-2" />
                ) : (
                  <AlertCircle className="h-5 w-5 text-yellow-500 mr-2" />
                )}
                <span className="text-sm text-gray-700 capitalize">{module.replace('_', ' ')}</span>
              </div>
            ))}
          </div>
        </div>

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <MetricCard
            icon={<DollarSign className="h-6 w-6 text-white" />}
            title="Model Accuracy"
            value={formatPercentage(analytics?.prediction_accuracy?.overall_accuracy || 0)}
            subtitle="Overall Prediction Accuracy"
            color="bg-blue-600"
          />
          <MetricCard
            icon={<Target className="h-6 w-6 text-white" />}
            title="Revenue Improvement"
            value={`${analytics?.business_impact?.revenue_improvement || 0}%`}
            subtitle="Cost-Aware vs Engagement-Only"
            color="bg-green-600"
          />
          <MetricCard
            icon={<Users className="h-6 w-6 text-white" />}
            title="Approval Rate"
            value={`${analytics?.hitl_metrics?.approval_rate || 0}%`}
            subtitle="Human-in-the-Loop"
            color="bg-purple-600"
          />
          <MetricCard
            icon={<Zap className="h-6 w-6 text-white" />}
            title="Avg Human Score"
            value={`${analytics?.hitl_metrics?.avg_human_score || 0}/10`}
            subtitle="Ad Quality Rating"
            color="bg-orange-600"
          />
        </div>

        {/* Charts Row */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          {/* Business Impact Chart */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">Business Impact: Cost-Aware vs Engagement-Only</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={businessImpactData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip formatter={(value) => formatCurrency(value)} />
                <Legend />
                <Bar dataKey="revenue" fill="#10b981" name="Revenue" />
              </BarChart>
            </ResponsiveContainer>
          </div>

          {/* Model Accuracy Chart */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">Prediction Accuracy Metrics</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={accuracyData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="metric" />
                <YAxis />
                <Tooltip formatter={(value) => `${value.toFixed(1)}%`} />
                <Bar dataKey="value" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Intent Distribution */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">Keyword Intent Distribution</h2>
            {analytics?.intent_distribution && (
              <div className="space-y-4">
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">High-Intent Keywords</span>
                  <span className="font-bold">{analytics.intent_distribution.high_intent_count}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Low-Intent Keywords</span>
                  <span className="font-bold">{analytics.intent_distribution.low_intent_count}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">High-Intent Avg CPC</span>
                  <span className="font-bold">${analytics.intent_distribution.high_intent_avg_cpc}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Low-Intent Avg CPC</span>
                  <span className="font-bold">${analytics.intent_distribution.low_intent_avg_cpc}</span>
                </div>
              </div>
            )}
          </div>

          {/* Human Patterns */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">Human Editing Patterns</h2>
            {insights?.human_patterns && (
              <div className="space-y-4">
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Headline Edit Rate</span>
                  <span className="font-bold">{insights.human_patterns.headline_edit_rate}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Description Edit Rate</span>
                  <span className="font-bold">{insights.human_patterns.description_edit_rate}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">CTA Edit Rate</span>
                  <span className="font-bold">{insights.human_patterns.cta_edit_rate}%</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Most Edited</span>
                  <span className="font-bold capitalize">{insights.human_patterns.most_edited_component}</span>
                </div>
              </div>
            )}
          </div>

          {/* Recommendations */}
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">AI Recommendations</h2>
            <div className="space-y-3">
              {insights?.recommendations?.length > 0 ? (
                insights.recommendations.map((rec, index) => (
                  <div key={index} className="flex items-start">
                    <Award className="h-5 w-5 text-blue-500 mr-2 mt-0.5 flex-shrink-0" />
                    <span className="text-sm text-gray-700">{rec}</span>
                  </div>
                ))
              ) : (
                <div className="text-sm text-gray-500">No recommendations available</div>
              )}
            </div>
          </div>
        </div>

        {/* Performance Metrics Table */}
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
          <h2 className="text-lg font-bold text-gray-900 mb-4">Model Performance Metrics</h2>
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Metric</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Value</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Status</th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">CPC MAPE</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {formatPercentage(analytics?.prediction_accuracy?.cpc_mape || 0)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                      Good
                    </span>
                  </td>
                </tr>
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">CVR MAPE</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {formatPercentage(analytics?.prediction_accuracy?.cvr_mape || 0)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                      Good
                    </span>
                  </td>
                </tr>
                <tr>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">Overall Accuracy</td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {formatPercentage(analytics?.prediction_accuracy?.overall_accuracy || 0)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-blue-100 text-blue-800">
                      Excellent
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CostAwareDashboard;
