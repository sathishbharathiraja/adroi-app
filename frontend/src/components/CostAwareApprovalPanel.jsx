import React, { useState, useEffect } from 'react';
import { Users, CheckCircle, XCircle, Edit3, Star, TrendingUp, DollarSign, Target } from 'lucide-react';

const CostAwareApprovalPanel = () => {
  const [pendingAds, setPendingAds] = useState([]);
  const [approvedAds, setApprovedAds] = useState([]);
  const [editingAd, setEditingAd] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPendingAds();
    fetchApprovedAds();
    const interval = setInterval(() => {
      fetchPendingAds();
      fetchApprovedAds();
    }, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchPendingAds = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/pending-ads');
      const data = await response.json();
      setPendingAds(data.pending_ads || []);
      setLoading(false);
    } catch (error) {
      console.error('Failed to fetch pending ads:', error);
      setLoading(false);
    }
  };

  const fetchApprovedAds = async () => {
    try {
      const response = await fetch('http://localhost:8081/api/approved-ads');
      const data = await response.json();
      setApprovedAds(data.approved_ads || []);
    } catch (error) {
      console.error('Failed to fetch approved ads:', error);
    }
  };

  const handleApproval = async (adId, approved, edits = {}, score = null, feedback = '') => {
    try {
      const response = await fetch('http://localhost:8081/api/approve-ad', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          ad_id: adId,
          approved,
          edited_headline: edits.headline,
          edited_description: edits.description,
          edited_cta: edits.cta,
          human_score: score,
          feedback
        })
      });

      if (response.ok) {
        await fetchPendingAds();
        await fetchApprovedAds();
        setEditingAd(null);
      }
    } catch (error) {
      console.error('Failed to process approval:', error);
    }
  };

  const startEditing = (ad) => {
    setEditingAd({
      ...ad,
      edited_headline: ad.headline,
      edited_description: ad.description,
      edited_cta: ad.call_to_action
    });
  };

  const saveEdits = () => {
    setEditingAd(null);
  };

  const AdCard = ({ ad, isPending = false }) => (
    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 hover:shadow-xl transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div className="flex items-center">
          <div className={`p-2 rounded-lg ${
            ad.cost_filter_passed ? 'bg-green-100' : 'bg-yellow-100'
          }`}>
            {ad.cost_filter_passed ? (
              <CheckCircle className="h-5 w-5 text-green-600" />
            ) : (
              <Target className="h-5 w-5 text-yellow-600" />
            )}
          </div>
          <div className="ml-3">
            <h3 className="font-bold text-gray-900">{ad.product}</h3>
            <p className="text-sm text-gray-600">{ad.audience}</p>
          </div>
        </div>
        <div className="text-right">
          <div className="text-lg font-bold text-green-600">
            ${ad.profit?.toFixed(2) || '0.00'}
          </div>
          <div className="text-xs text-gray-500">Projected Profit</div>
        </div>
      </div>

      <div className="space-y-3">
        <div>
          <label className="text-sm font-medium text-gray-700">Headline</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {editingAd?.ad_id === ad.ad_id ? (
              <input
                type="text"
                value={editingAd.edited_headline}
                onChange={(e) => setEditingAd({...editingAd, edited_headline: e.target.value})}
                className="w-full px-2 py-1 border border-blue-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            ) : (
              ad.headline
            )}
          </div>
        </div>
        
        <div>
          <label className="text-sm font-medium text-gray-700">Description</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {editingAd?.ad_id === ad.ad_id ? (
              <textarea
                value={editingAd.edited_description}
                onChange={(e) => setEditingAd({...editingAd, edited_description: e.target.value})}
                className="w-full px-2 py-1 border border-blue-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
                rows={2}
              />
            ) : (
              ad.description
            )}
          </div>
        </div>
        
        <div>
          <label className="text-sm font-medium text-gray-700">Call to Action</label>
          <div className="mt-1 p-3 bg-gray-50 rounded-lg text-gray-900">
            {editingAd?.ad_id === ad.ad_id ? (
              <input
                type="text"
                value={editingAd.edited_cta}
                onChange={(e) => setEditingAd({...editingAd, edited_cta: e.target.value})}
                className="w-full px-2 py-1 border border-blue-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            ) : (
              ad.call_to_action
            )}
          </div>
        </div>
      </div>

      <div className="mt-4 pt-4 border-t border-gray-200">
        <div className="grid grid-cols-3 gap-4 text-sm">
          <div>
            <span className="text-gray-600">CPC:</span>
            <span className="ml-1 font-medium">${ad.predicted_cpc?.toFixed(2)}</span>
          </div>
          <div>
            <span className="text-gray-600">CVR:</span>
            <span className="ml-1 font-medium">{((ad.predicted_cvr || 0) * 100).toFixed(1)}%</span>
          </div>
          <div>
            <span className="text-gray-600">ROI:</span>
            <span className="ml-1 font-medium">{ad.roi?.toFixed(1)}%</span>
          </div>
        </div>
      </div>

      {isPending && (
        <div className="mt-4 space-y-3">
          {/* Human Score */}
          <div>
            <label className="text-sm font-medium text-gray-700">Human Score (1-10)</label>
            <div className="flex items-center mt-1">
              {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((score) => (
                <button
                  key={score}
                  onClick={() => setEditingAd(editingAd ? {...editingAd, human_score: score} : null)}
                  className={`p-1 mr-1 rounded ${
                    editingAd?.human_score === score
                      ? 'bg-blue-500 text-white'
                      : 'bg-gray-200 text-gray-700'
                  }`}
                >
                  <Star className="h-4 w-4" fill={editingAd?.human_score === score ? 'currentColor' : 'none'} />
                </button>
              ))}
              {editingAd?.human_score && (
                <span className="ml-2 text-sm font-medium">{editingAd.human_score}/10</span>
              )}
            </div>
          </div>

          {/* Feedback */}
          <div>
            <label className="text-sm font-medium text-gray-700">Feedback</label>
            <textarea
              value={editingAd?.feedback || ''}
              onChange={(e) => setEditingAd({...editingAd, feedback: e.target.value})}
              className="w-full mt-1 px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              rows={2}
              placeholder="Provide feedback for the AI..."
            />
          </div>

          {/* Action Buttons */}
          <div className="flex space-x-3">
            {editingAd?.ad_id === ad.ad_id ? (
              <>
                <button
                  onClick={() => handleApproval(
                    ad.ad_id,
                    true,
                    {
                      headline: editingAd.edited_headline !== ad.headline ? editingAd.edited_headline : undefined,
                      description: editingAd.edited_description !== ad.description ? editingAd.edited_description : undefined,
                      cta: editingAd.edited_cta !== ad.call_to_action ? editingAd.edited_cta : undefined
                    },
                    editingAd.human_score,
                    editingAd.feedback
                  )}
                  className="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 flex items-center justify-center"
                >
                  <CheckCircle className="h-4 w-4 mr-2" />
                  Approve
                </button>
                <button
                  onClick={() => handleApproval(
                    ad.ad_id,
                    false,
                    {},
                    editingAd.human_score,
                    editingAd.feedback
                  )}
                  className="flex-1 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 flex items-center justify-center"
                >
                  <XCircle className="h-4 w-4 mr-2" />
                  Reject
                </button>
                <button
                  onClick={saveEdits}
                  className="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
                >
                  Cancel
                </button>
              </>
            ) : (
              <>
                <button
                  onClick={() => startEditing(ad)}
                  className="flex-1 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 flex items-center justify-center"
                >
                  <Edit3 className="h-4 w-4 mr-2" />
                  Edit & Review
                </button>
                <button
                  onClick={() => handleApproval(ad.ad_id, true)}
                  className="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 flex items-center justify-center"
                >
                  <CheckCircle className="h-4 w-4 mr-2" />
                  Quick Approve
                </button>
              </>
            )}
          </div>
        </div>
      )}

      {!isPending && (
        <div className="mt-4 p-3 bg-green-50 rounded-lg">
          <div className="flex items-center">
            <CheckCircle className="h-5 w-5 text-green-600 mr-2" />
            <span className="text-green-800 font-medium">Approved</span>
          </div>
          {ad.human_score && (
            <div className="mt-2 text-sm text-green-700">
              Human Score: {ad.human_score}/10
            </div>
          )}
        </div>
      )}
    </div>
  );

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading Approval Panel...</p>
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
              <Users className="h-8 w-8 text-blue-600" />
              <h1 className="ml-3 text-xl font-bold text-gray-900">Human-in-the-Loop Approval</h1>
            </div>
            <div className="text-sm text-gray-600">
              AdROI | Cost-Aware AI by Sathish B
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <div className="flex items-center">
              <div className="p-3 rounded-lg bg-yellow-100">
                <Target className="h-6 w-6 text-yellow-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Pending Review</p>
                <p className="text-2xl font-bold text-gray-900">{pendingAds.length}</p>
              </div>
            </div>
          </div>
          
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <div className="flex items-center">
              <div className="p-3 rounded-lg bg-green-100">
                <CheckCircle className="h-6 w-6 text-green-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Approved</p>
                <p className="text-2xl font-bold text-gray-900">{approvedAds.length}</p>
              </div>
            </div>
          </div>
          
          <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
            <div className="flex items-center">
              <div className="p-3 rounded-lg bg-blue-100">
                <DollarSign className="h-6 w-6 text-blue-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Projected Profit</p>
                <p className="text-2xl font-bold text-gray-900">
                  ${[...pendingAds, ...approvedAds].reduce((sum, ad) => sum + (ad.profit || 0), 0).toFixed(0)}
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Pending Ads */}
        {pendingAds.length > 0 && (
          <div className="mb-8">
            <h2 className="text-lg font-bold text-gray-900 mb-4">Pending Approval ({pendingAds.length})</h2>
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {pendingAds.map((ad) => (
                <AdCard key={ad.ad_id} ad={ad} isPending={true} />
              ))}
            </div>
          </div>
        )}

        {/* Approved Ads */}
        {approvedAds.length > 0 && (
          <div>
            <h2 className="text-lg font-bold text-gray-900 mb-4">Approved Ads ({approvedAds.length})</h2>
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {approvedAds.map((ad) => (
                <AdCard key={ad.ad_id} ad={ad} isPending={false} />
              ))}
            </div>
          </div>
        )}

        {pendingAds.length === 0 && approvedAds.length === 0 && (
          <div className="text-center py-12">
            <Users className="h-12 w-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">No Ads to Review</h3>
            <p className="text-gray-600">Generate some cost-aware ads to begin the approval process.</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default CostAwareApprovalPanel;
