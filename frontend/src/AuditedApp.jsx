import React, { useState, useEffect } from 'react';
import CleanFunctionalDashboard from './components/CleanFunctionalDashboard';
import FunctionalAdGenerator from './components/FunctionalAdGenerator';
import FunctionalApprovalPanel from './components/FunctionalApprovalPanel';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/Tabs';
import { getSystemStatus } from './services/api';

function AuditedApp() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [systemInfo, setSystemInfo] = useState(null);

  useEffect(() => {
    document.title = 'AdROI | Cost-Aware AI';
    
    // Fetch system status to verify backend is on port 8081
    const fetchSystemInfo = async () => {
      try {
        const status = await getSystemStatus();
        setSystemInfo(status);
        console.log('🔍 System Status:', status);
      } catch (error) {
        console.error('❌ Failed to fetch system status:', error);
      }
    };

    fetchSystemInfo();
    const interval = setInterval(fetchSystemInfo, 10000); // Check every 10 seconds
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header with Branding Check */}
      <div className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <div className="w-8 h-8 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-sm">AI</span>
              </div>
              <h1 className="ml-3 text-xl font-bold text-gray-900">AdROI | Cost-Aware AI</h1>
              <span className="ml-2 px-2 py-1 text-xs bg-green-100 text-green-800 rounded-full">
                Audited System
              </span>
              {systemInfo?.port === 8081 && (
                <span className="ml-2 px-2 py-1 text-xs bg-blue-100 text-blue-800 rounded-full">
                  Port 8081
                </span>
              )}
            </div>
            <div className="text-sm text-gray-600">
              Author: Sathish B | Audited Cost-Aware LLM System
            </div>
          </div>
        </div>
      </div>

      {/* System Status Banner */}
      {systemInfo && (
        <div className="bg-blue-50 border-b border-blue-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-6">
                <div className="flex items-center">
                  <div className={`w-3 h-3 rounded-full mr-2 ${
                    systemInfo.system_health === 'operational' ? 'bg-green-500' : 'bg-red-500'
                  }`}></div>
                  <span className="text-sm font-medium">
                    Backend: {systemInfo.system_health === 'operational' ? 'Operational' : 'Error'}
                  </span>
                </div>
                <div className="flex items-center">
                  <div className={`w-3 h-3 rounded-full mr-2 ${
                    systemInfo.port === 8081 ? 'bg-green-500' : 'bg-red-500'
                  }`}></div>
                  <span className="text-sm font-medium">
                    Port: {systemInfo.port || 'Unknown'}
                  </span>
                </div>
                <div className="flex items-center">
                  <div className={`w-3 h-3 rounded-full mr-2 ${
                    systemInfo.cors_configured ? 'bg-green-500' : 'bg-red-500'
                  }`}></div>
                  <span className="text-sm font-medium">
                    CORS: {systemInfo.cors_configured ? 'Configured' : 'Not Configured'}
                  </span>
                </div>
                <div className="flex items-center">
                  <div className={`w-3 h-3 rounded-full mr-2 ${
                    systemInfo.data_source === 'REAL_CSV_DATA' ? 'bg-green-500' : 'bg-red-500'
                  }`}></div>
                  <span className="text-sm font-medium">
                    Data: {systemInfo.data_source || 'Unknown'}
                  </span>
                </div>
              </div>
              <div className="text-sm text-gray-600">
                Weighted Scoring: {systemInfo.weighted_scoring === 'ACTIVE' ? 'Active' : 'Inactive'}
              </div>
            </div>
          </div>
        </div>
      )}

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
          <CleanFunctionalDashboard />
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

export default AuditedApp;
