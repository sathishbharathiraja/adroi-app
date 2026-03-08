import React, { useState } from 'react';
import { Check, X, Clock, TrendingUp, DollarSign } from 'lucide-react';
function ApprovalPanel({ pendingAds, onApprove }) {
  const [feedback, setFeedback] = useState({});
  const handleApproval = (ad, approved) => {
    onApprove(ad.ad_id, approved, feedback[ad.ad_id] || '');
    setFeedback(prev => {
      const updated = { ...prev };
      delete updated[ad.ad_id];
      return updated;
    });
  };
  if (pendingAds.length === 0) {
    return (
      <div className="glass-card p-12 text-center">
        <Clock className="w-16 h-16 mx-auto mb-4 text-gray-400" />
        <h3 className="text-xl font-semibold mb-2">No Pending Approvals</h3>
        <p className="text-gray-400">Generated ads will appear here for review</p>
      </div>
    );
  }
  return (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold mb-2">Human-in-the-Loop Approval</h2>
        <p className="text-sm text-gray-400">Review cost analysis before deployment</p>
      </div>
      {pendingAds.map(ad => (
        <div key={ad.ad_id} className="glass-card p-6">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h3 className="text-lg font-bold">{ad.ad_id}</h3>
              <p className="text-sm text-gray-400">
                Generated: {new Date(ad.timestamp).toLocaleString()}
              </p>
            </div>
            
            <div className={`px-3 py-1 rounded-full text-sm ${
              ad.profit_score > 0.7 
                ? 'bg-green-500/20 text-green-400' 
                : 'bg-yellow-500/20 text-yellow-400'
            }`}>
              Profit Score: {ad.profit_score}
            </div>
          </div>
          {/* Cost Analysis */}
          <div className="glass-card bg-white/5 p-4 mb-4">
            <h4 className="font-semibold mb-3">Cost Analysis</h4>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
              <div>
                <div className="text-xs text-gray-400">Predicted CPC</div>
                <div className="font-bold">${ad.predicted_cpc}</div>
              </div>
              <div>
                <div className="text-xs text-gray-400">Conv. Probability</div>
                <div className="font-bold">{(ad.conversion_probability * 100).toFixed(1)}%</div>
              </div>
              <div>
                <div className="text-xs text-gray-400">Est. ROI</div>
                <div className="font-bold text-green-400">{ad.estimated_roi}%</div>
              </div>
              <div>
                <div className="text-xs text-gray-400">Status</div>
                <div className="font-bold text-yellow-400">Pending Review</div>
              </div>
            </div>
            
            {/* ROI Formula Display */}
            <div className="mt-3 p-2 bg-black/30 rounded text-xs font-mono">
              ROI = (Revenue - Spend) / Spend × 100 = {ad.estimated_roi}%
            </div>
          </div>
          {/* Ad Copy */}
          {ad.ad_copy && (
            <div className="space-y-3 mb-4">
              <div className="glass-card bg-white/5 p-3">
                <span className="text-xs text-gray-400">Headline:</span>
                <div className="font-bold">{ad.ad_copy.headline}</div>
              </div>
              <div className="glass-card bg-white/5 p-3">
                <span className="text-xs text-gray-400">Description:</span>
                <div>{ad.ad_copy.description}</div>
              </div>
              <div className="glass-card bg-white/5 p-3">
                <span className="text-xs text-gray-400">CTA:</span>
                <div className="font-semibold text-blue-400">{ad.ad_copy.call_to_action}</div>
              </div>
            </div>
          )}
          {/* Feedback Input */}
          <div className="mb-4">
            <label className="block text-sm font-medium mb-2">Feedback (Optional)</label>
            <textarea
              value={feedback[ad.ad_id] || ''}
              onChange={(e) => setFeedback(prev => ({ ...prev, [ad.ad_id]: e.target.value }))}
              className="w-full p-3 glass-card bg-white/5 border-white/20 rounded-lg focus:outline-none focus:border-blue-400"
              placeholder="Add notes or feedback..."
              rows="2"
            />
          </div>
          {/* Action Buttons */}
          <div className="flex space-x-4">
            <button
              onClick={() => handleApproval(ad, true)}
              className="flex-1 glass-button bg-green-500/20 hover:bg-green-500/30 border-green-500/50"
            >
              <Check className="w-4 h-4 inline mr-2" />
              Approve & Deploy
            </button>
            <button
              onClick={() => handleApproval(ad, false)}
              className="flex-1 glass-button bg-red-500/20 hover:bg-red-500/30 border-red-500/50"
            >
              <X className="w-4 h-4 inline mr-2" />
              Reject
            </button>
          </div>
        </div>
      ))}
    </div>
  );
}
export default ApprovalPanel;
