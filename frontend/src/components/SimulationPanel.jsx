import React, { useState } from 'react';
import { BarChart3, DollarSign, TrendingUp, Target, Play, AlertCircle, CheckCircle } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts';
import '../production.css';

const SimulationPanel = ({ token = "demo-token" }) => {
  const [campaigns, setCampaigns] = useState([]);
  const [selectedCampaign, setSelectedCampaign] = useState('');
  const [simulationType, setSimulationType] = useState('ctr');
  const [simulationResults, setSimulationResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  React.useEffect(() => {
    fetchCampaigns();
  }, []);

  const fetchCampaigns = async () => {
    try {
      const response = await fetch('http://localhost:8085/api/campaigns');
      if (response.ok) {
        const data = await response.json();
        setCampaigns(data);
      }
    } catch (err) {
      console.error('Failed to fetch campaigns');
    }
  };

  const runSimulation = async () => {
    if (!selectedCampaign) {
      setError('Please select a campaign');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch(`http://localhost:8085/api/simulate/${selectedCampaign}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          simulation_type: simulationType,
          parameters: {
            timeframe: '30_days',
            confidence_level: 0.95
          }
        })
      });

      if (response.ok) {
        const data = await response.json();
        setSimulationResults(data);
      } else {
        setError('Failed to run simulation');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const getSimulationIcon = () => {
    switch (simulationType) {
      case 'ctr': return <Target className="w-6 h-6 text-blue-400" />;
      case 'cpc': return <DollarSign className="w-6 h-6 text-green-400" />;
      case 'roas': return <TrendingUp className="w-6 h-6 text-purple-400" />;
      default: return <BarChart3 className="w-6 h-6 text-gray-400" />;
    }
  };

  const getSimulationTitle = () => {
    switch (simulationType) {
      case 'ctr': return 'Click-Through Rate Simulation';
      case 'cpc': return 'Cost-Per-Click Simulation';
      case 'roas': return 'Return on Ad Spend Simulation';
      default: return 'Marketing Simulation';
    }
  };

  const prepareChartData = () => {
    if (!simulationResults) return [];

    return Object.entries(simulationResults.results).map(([scenario, data]) => ({
      scenario: scenario.charAt(0).toUpperCase() + scenario.slice(1),
      value: data.cpc || data.ctr || data.roas || 0,
      revenue: data.revenue || 0,
      profit: data.profit || 0,
      conversions: data.conversions || 0,
      clicks: data.clicks || data.estimated_clicks || 0
    }));
  };

  return (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <div className="flex items-center mb-6">
          {getSimulationIcon()}
          <h2 className="text-2xl font-bold text-white ml-3">{getSimulationTitle()}</h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Select Campaign</label>
            <select
              value={selectedCampaign}
              onChange={(e) => setSelectedCampaign(e.target.value)}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Choose a campaign...</option>
              {campaigns.map((campaign) => (
                <option key={campaign.id} value={campaign.id}>
                  {campaign.name} - {campaign.keyword}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Simulation Type</label>
            <select
              value={simulationType}
              onChange={(e) => setSimulationType(e.target.value)}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="ctr">Click-Through Rate (CTR)</option>
              <option value="cpc">Cost-Per-Click (CPC)</option>
              <option value="roas">Return on Ad Spend (ROAS)</option>
            </select>
          </div>

          <div className="flex items-end">
            <button
              onClick={runSimulation}
              disabled={loading || !selectedCampaign}
              className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
            >
              <Play className="w-4 h-4" />
              {loading ? 'Running Simulation...' : 'Run Simulation'}
            </button>
          </div>
        </div>

        {error && (
          <div className="bg-red-500/20 border border-red-500/50 rounded-lg p-3">
            <p className="text-red-300 text-sm flex items-center">
              <AlertCircle className="w-4 h-4 mr-2" />
              {error}
            </p>
          </div>
        )}
      </div>

      {simulationResults && (
        <div className="glass-card p-6">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-white">Simulation Results</h3>
            <span className="text-gray-400 text-sm">
              Simulation ID: {simulationResults.simulation_id}
            </span>
          </div>

          {/* Results Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            {Object.entries(simulationResults.results).map(([scenario, data]) => (
              <div key={scenario} className="bg-white/5 rounded-lg p-4 border border-white/10">
                <h4 className="text-white font-semibold mb-3 capitalize">{scenario}</h4>
                <div className="space-y-2">
                  {simulationType === 'ctr' && (
                    <>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">CTR</span>
                        <span className="text-white font-medium">{(data.ctr * 100).toFixed(2)}%</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">Clicks</span>
                        <span className="text-white font-medium">{data.estimated_clicks.toLocaleString()}</span>
                      </div>
                    </>
                  )}
                  {simulationType === 'cpc' && (
                    <>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">CPC</span>
                        <span className="text-white font-medium">${data.cpc}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">Max Clicks</span>
                        <span className="text-white font-medium">{data.max_clicks.toLocaleString()}</span>
                      </div>
                    </>
                  )}
                  {simulationType === 'roas' && (
                    <>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">ROAS</span>
                        <span className="text-white font-medium">{data.roas}x</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">Revenue</span>
                        <span className="text-white font-medium">${data.revenue.toLocaleString()}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">Profit</span>
                        <span className={`font-medium ${data.profit > 0 ? 'text-green-400' : data.profit < 0 ? 'text-red-400' : 'text-yellow-400'}`}>
                          ${data.profit.toLocaleString()}
                        </span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-gray-400 text-sm">Status</span>
                        <span className={`text-sm font-medium ${
                          data.status === 'profitable' ? 'text-green-400' : 
                          data.status === 'breakeven' ? 'text-yellow-400' : 'text-red-400'
                        }`}>
                          {data.status.toUpperCase()}
                        </span>
                      </div>
                    </>
                  )}
                </div>
              </div>
            ))}
          </div>

          {/* Charts */}
          <div className="space-y-6">
            {simulationType === 'roas' && (
              <div>
                <h4 className="text-white font-semibold mb-4">Revenue vs Profit Analysis</h4>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={prepareChartData()}>
                    <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                    <XAxis dataKey="scenario" stroke="#9ca3af" />
                    <YAxis stroke="#9ca3af" />
                    <Tooltip 
                      contentStyle={{ 
                        backgroundColor: 'rgba(0,0,0,0.8)', 
                        border: '1px solid rgba(255,255,255,0.2)',
                        borderRadius: '8px'
                      }}
                      labelStyle={{ color: '#fff' }}
                    />
                    <Legend />
                    <Bar dataKey="revenue" fill="#3b82f6" name="Revenue" />
                    <Bar dataKey="profit" fill="#22c55e" name="Profit" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            )}

            <div>
              <h4 className="text-white font-semibold mb-4">
                {simulationType === 'ctr' ? 'Click Estimates' : simulationType === 'cpc' ? 'Cost Analysis' : 'Performance Metrics'}
              </h4>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={prepareChartData()}>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
                  <XAxis dataKey="scenario" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" />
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
                    dataKey="value" 
                    stroke={simulationType === 'ctr' ? '#3b82f6' : simulationType === 'cpc' ? '#22c55e' : '#a855f7'} 
                    strokeWidth={2}
                    dot={{ fill: simulationType === 'ctr' ? '#3b82f6' : simulationType === 'cpc' ? '#22c55e' : '#a855f7', r: 4 }}
                    name={simulationType.toUpperCase()}
                  />
                  {simulationType === 'roas' && (
                    <Line 
                      type="monotone" 
                      dataKey="conversions" 
                      stroke="#f59e0b" 
                      strokeWidth={2}
                      dot={{ fill: '#f59e0b', r: 4 }}
                      name="Conversions"
                    />
                  )}
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default SimulationPanel;
