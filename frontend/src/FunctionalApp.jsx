import React, { useState, useEffect } from 'react';
import FunctionalDashboard from './components/FunctionalDashboard';
import FunctionalAdGenerator from './components/FunctionalAdGenerator';
import FunctionalApprovalPanel from './components/FunctionalApprovalPanel';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/Tabs';

function FunctionalApp() {
  const [activeTab, setActiveTab] = useState('dashboard');

  useEffect(() => {
    document.title = 'AdROI | Cost-Aware AI';
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header with Branding */}
      <div className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <div className="w-8 h-8 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-sm">AI</span>
              </div>
              <h1 className="ml-3 text-xl font-bold text-gray-900">AdROI | Cost-Aware AI</h1>
              <span className="ml-2 px-2 py-1 text-xs bg-green-100 text-green-800 rounded-full">
                Functional System v2.0
              </span>
            </div>
            <div className="text-sm text-gray-600">
              Author: Sathish B | Cost-Aware Human-in-the-Loop LLM System
            </div>
          </div>
        </div>
      </div>

      <Tabs value={activeTab} onValueChange={setActiveTab}>
        <TabsList className="bg-white shadow-md border-b border-gray-200 p-1 mb-0">
          <TabsTrigger value="dashboard" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            <div className="flex items-center">
              <div className="w-4 h-4 bg-blue-600 rounded mr-2"></div>
              Functional Dashboard
            </div>
          </TabsTrigger>
          <TabsTrigger value="generator" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            <div className="flex items-center">
              <div className="w-4 h-4 bg-green-600 rounded mr-2"></div>
              AI Keyword Generator
            </div>
          </TabsTrigger>
          <TabsTrigger value="approval" className="px-6 py-3 rounded-lg data-[state=active]:bg-blue-600 data-[state=active]:text-white">
            <div className="flex items-center">
              <div className="w-4 h-4 bg-purple-600 rounded mr-2"></div>
              Functional Approval
            </div>
          </TabsTrigger>
        </TabsList>
        
        <TabsContent value="dashboard">
          <FunctionalDashboard />
        </TabsContent>
        
        <TabsContent value="generator">
          <FunctionalAdGenerator />
        </TabsContent>
        
        <TabsContent value="approval">
          <FunctionalApprovalPanel />
        </TabsContent>
      </Tabs>
    </div>
  );
}

export default FunctionalApp;
