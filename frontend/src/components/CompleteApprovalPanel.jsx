import React, { useState, useEffect } from 'react';
import { Clock, CheckCircle, XCircle, Edit, Trophy, AlertTriangle, TrendingUp, DollarSign, Zap } from 'lucide-react';
import '../production.css';

const CompleteApprovalPanel = ({ token = "demo-token" }) => {
  const [pendingAds, setPendingAds] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchPendingAds();
  }, []);

  const fetchPendingAds = async () => {
    try {
      const response = await fetch('http://localhost:8083/api/pending-ads');
      if (response.ok) {
        const data = await response.json();
        setPendingAds(data);
      }
    } catch (err) {
      setError('Failed to fetch pending ads');
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (adId) => {
    try {
      const response = await fetch(`http://localhost:8083/api/approve-ad/${adId}`, {
        method: 'POST'
      });

      if (response.ok) {
        setPendingAds(pendingAds.filter(ad => ad.ad_id !== adId));
      }
    } catch (err) {
      alert('Failed to approve ad');
    }
  };

  const handleReject = async (adId) => {
    try {
      const response = await fetch(`http://localhost:8083/api/reject-ad/${adId}`, {
        method: 'POST'
      });

      if (response.ok) {
        setPendingAds(pendingAds.filter(ad => ad.ad_id !== adId));
      }
    } catch (err) {
      alert('Failed to reject ad');
    }
  };

  if (loading) {
    return (
      <div className="glass-card p-12 text-center">
        <div className="text-white">Loading pending ads...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="glass-card p-12 text-center">
        <AlertTriangle className="w-16 h-16 text-red-400 mx-auto mb-4" />
        <p className="text-red-300">{error}</p>
      </div>
    );
  }

  if (pendingAds.length === 0) {
    return (
      <div className="glass-card p-12 text-center">
        <Clock className="w-16 h-16 mx-auto mb-4 text-gray-400" />
        <h3 className="text-xl font-semibold mb-2 text-white">No Pending Approvals</h3>
        <p className="text-gray-400">Generated ads will appear here for review</p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold text-white">Human-in-the-Loop Approval</h2>
            <p className="text-sm text-gray-400">Review and approve ads before simulation</p>
          </div>
          <div className="flex items-center gap-2">
            <Trophy className="w-5 h-5 text-yellow-400" />
            <span className="text-yellow-400 font-medium">
              {pendingAds.length} Pending
            </span>
          </div>
        </div>
      </div>

      {pendingAds.map(ad => (
        <div key={ad.ad_id} className="glass-card p-6">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h3 className="text-lg font-bold text-white">{ad.ad_id}</h3>
              <p className="text-sm text-gray-400">
                Campaign: {ad.campaign_name} | Variant {ad.variant}
              </p>
              <p className="text-sm text-gray-400">
                Generated: {new Date(ad.created_at).toLocaleString()}
              </p>
            </div>
            
            <div className={`px-3 py-1 rounded-full text-sm font-medium ${
              ad.profit_score > 0.7 
                ? 'bg-green-500/20 text-green-400' 
                : ad.profit_score > 0.4
                ? 'bg-yellow-500/20 text-yellow-400'
                : 'bg-red-500/20 text-red-400'
            }`}>
              <TrendingUp className="inline w-4 h-4 mr-1" />
              Profit Score: {(ad.profit_score * 100).toFixed(1)}%
            </div>
          </div>

          {/* Ad Content */}
          <div className="bg-white/5 rounded-lg p-4 mb-4">
            <h4 className="font-bold text-white mb-2">{ad.headline}</h4>
            <p className="text-gray-300">{ad.description}</p>
          </div>

          {/* CPC and Profit Analysis */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
            <div className="bg-white/5 rounded-lg p-3">
              <div className="flex items-center gap-2 mb-1">
                <DollarSign className="w-4 h-4 text-blue-400" />
                <span className="text-sm text-gray-400">CPC</span>
              </div>
              <p className="text-lg font-bold text-blue-400">
                ${ad.cpc.toFixed(2)}
              </p>
            </div>
            
            <div className="bg-white/5 rounded-lg p-3">
              <div className="flex items-center gap-2 mb-1">
                <Zap className="w-4 h-4 text-yellow-400" />
                <span className="text-sm text-gray-400">Profit Potential</span>
              </div>
              <p className="text-lg font-bold text-yellow-400">
                {ad.profit_score > 0.7 ? 'High' : ad.profit_score > 0.4 ? 'Medium' : 'Low'}
              </p>
            </div>
            
            <div className="bg-white/5 rounded-lg p-3">
              <div className="flex items-center gap-2 mb-1">
                <Trophy className="w-4 h-4 text-purple-400" />
                <span className="text-sm text-gray-400">Variant</span>
              </div>
              <p className="text-lg font-bold text-purple-400">#{ad.variant}</p>
            </div>
          </div>

          {/* Optimization Formula Display */}
          <div className="bg-white/5 rounded-lg p-3 mb-4 border border-white/10">
            <h5 className="text-white font-semibold mb-2 text-sm">Optimization Formula</h5>
            <div className="text-xs text-cyan-400 font-mono">
              Profit = (CVR × Price) - CPC
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex gap-3">
            <button
              onClick={() => handleApprove(ad.ad_id)}
              className="flex-1 bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded-lg font-medium flex items-center justify-center gap-2 transition-colors"
            >
              <CheckCircle className="w-5 h-5" />
              Approve for Simulation
            </button>
            
            <button
              onClick={() => handleReject(ad.ad_id)}
              className="flex-1 bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-lg font-medium flex items-center justify-center gap-2 transition-colors"
            >
              <XCircle className="w-5 h-5" />
              Reject
            </button>
          </div>
        </div>
      ))}
    </div>
  );
};

export default CompleteApprovalPanel;
