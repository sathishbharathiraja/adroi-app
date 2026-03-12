import React, { useState, useEffect } from 'react';
import CostAwareDashboard from './components/CostAwareDashboard';
import CostAwareAdGenerator from './components/CostAwareAdGenerator';
import CostAwareApprovalPanel from './components/CostAwareApprovalPanel';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/Tabs';

function CostAwareApp() {
  const [activeTab, setActiveTab] = useState('dashboard');

  useEffect(() => {
    document.title = 'AdROI | Cost-Aware AI';
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      <Tabs value={activeTab} onValueChange={setActiveTab}>
        <TabsList className="bg-white shadow-md border-b border-gray-200 p-1 mb-0">
          <TabsTrigger value="dashboard" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            Analytics Dashboard
          </TabsTrigger>
          <TabsTrigger value="generator" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            Cost-Aware Generator
          </TabsTrigger>
          <TabsTrigger value="approval" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            HITL Approval
          </TabsTrigger>
        </TabsList>
        
        <TabsContent value="dashboard">
          <CostAwareDashboard />
        </TabsContent>
        
        <TabsContent value="generator">
          <CostAwareAdGenerator />
        </TabsContent>
        
        <TabsContent value="approval">
          <CostAwareApprovalPanel />
        </TabsContent>
      </Tabs>
    </div>
  );
}

export default CostAwareApp;
