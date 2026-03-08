import React, { useState, useEffect } from 'react';
import ProfessionalDashboard from './components/ProfessionalDashboard';
import AdGenerator from './components/AdGenerator';
import ApprovalPanel from './components/ApprovalPanel';
import Header from './components/Header';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/Tabs';
import API_CONFIG from './apiConfig';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [pendingAds, setPendingAds] = useState([]);
  
  useEffect(() => {
    document.title = 'AdROI | Cost-Aware AI';
  }, []);
  
  const handleAdGenerated = (adData) => {
    setPendingAds(prev => [adData, ...prev]);
    setActiveTab('approval');
  };
  
  const handleApproval = async (adId, approved, feedback) => {
    try {
      console.log('=== APPROVING AD ===');
      console.log('Approval data:', { adId, approved, feedback });
      
      const result = await API_CONFIG.fetchWithFallback('/api/approve-ad', {
        method: 'POST',
        body: JSON.stringify({ ad_id: adId, approved, feedback })
      });
      
      console.log('Approval successful:', result);
      
      setPendingAds(prev => prev.filter(ad => ad.ad_id !== adId));
      
      // Show success notification (you can enhance this)
      console.log(result.message);
    } catch (error) {
      console.error('=== AD APPROVAL FAILED ===', error);
      // Still remove from pending list for better UX
      setPendingAds(prev => prev.filter(ad => ad.ad_id !== adId));
    }
  };
  return (
    <div className="min-h-screen bg-[#020617] text-white">
      <Header />
      
      <main className="container mx-auto px-4 py-8">
        <Tabs value={activeTab} onValueChange={setActiveTab}>
          <TabsList className="glass-card p-1 mb-8">
            <TabsTrigger value="dashboard">Dashboard</TabsTrigger>
            <TabsTrigger value="generator">Ad Generator</TabsTrigger>
            <TabsTrigger value="approval">
              Approval Queue 
              {pendingAds.length > 0 && (
                <span className="ml-2 px-2 py-0.5 text-xs bg-red-500 rounded-full">
                  {pendingAds.length}
                </span>
              )}
            </TabsTrigger>
          </TabsList>
          
          <TabsContent value="dashboard">
            <ProfessionalDashboard />
          </TabsContent>
          
          <TabsContent value="generator">
            <AdGenerator onAdGenerated={handleAdGenerated} />
          </TabsContent>
          
          <TabsContent value="approval">
            <ApprovalPanel 
              pendingAds={pendingAds}
              onApprove={handleApproval}
            />
          </TabsContent>
        </Tabs>
      </main>
    </div>
  );
}
export default App;
