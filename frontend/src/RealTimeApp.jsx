import React, { useState, useEffect } from 'react';
import { LogOut, Plus, Target, BarChart3, Users, Settings, Menu, X, Search, Play, TrendingUp } from 'lucide-react';
import CompleteCampaignForm from './components/CompleteCampaignForm';
import RealTimeDashboard from './components/RealTimeDashboard';
import CompleteApprovalPanel from './components/CompleteApprovalPanel';
import KeywordGenerator from './components/KeywordGenerator';
import SimulationPanel from './components/SimulationPanel';
import './production.css';

const RealTimeApp = () => {
  const [activeTab, setActiveTab] = useState('realtime');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  
  // Demo user data
  const user = {
    email: 'demo@company.com',
    company_name: 'Demo Company'
  };
  
  const token = 'demo-token'; // Demo token for API calls

  const refreshData = () => {
    // Force refresh of dashboard data
    window.location.reload();
  };

  const navigation = [
    { id: 'realtime', name: 'Real-Time Tracking', icon: TrendingUp },
    { id: 'campaigns', name: 'Campaigns', icon: Target },
    { id: 'keywords', name: 'Keyword Generator', icon: Search },
    { id: 'approval', name: 'Approval', icon: Users },
    { id: 'simulation', name: 'Simulations', icon: Play },
    { id: 'settings', name: 'Settings', icon: Settings },
  ];

  return (
    <div className="gradient-bg min-h-screen">
      {/* Sidebar */}
      <div className={`fixed inset-y-0 left-0 z-50 w-64 glass-sidebar transform transition-transform duration-300 ease-in-out ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'} lg:translate-x-0`}>
        <div className="flex flex-col h-full">
          {/* Logo */}
          <div className="p-6 border-b border-white/10">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold">AR</span>
              </div>
              <div>
                <h1 className="text-white font-bold">AdROI</h1>
                <p className="text-gray-400 text-xs">Real-Time Edition</p>
              </div>
            </div>
          </div>

          {/* User Info */}
          <div className="p-4 border-b border-white/10">
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-gradient-to-r from-purple-500 to-pink-500 rounded-full flex items-center justify-center">
                <span className="text-white text-sm font-bold">D</span>
              </div>
              <div className="flex-1">
                <p className="text-white text-sm font-medium">{user.company_name}</p>
                <p className="text-gray-400 text-xs">{user.email}</p>
              </div>
            </div>
          </div>

          {/* Navigation */}
          <nav className="flex-1 p-4">
            <div className="space-y-2">
              {navigation.map((item) => {
                const Icon = item.icon;
                return (
                  <button
                    key={item.id}
                    onClick={() => {
                      setActiveTab(item.id);
                      setSidebarOpen(false);
                    }}
                    className={`w-full flex items-center space-x-3 px-4 py-3 rounded-lg text-left transition-all glass-button ${
                      activeTab === item.id ? 'active' : 'text-gray-300 hover:text-white'
                    }`}
                  >
                    <Icon className="w-5 h-5" />
                    <span className="font-medium">{item.name}</span>
                  </button>
                );
              })}
            </div>
          </nav>

          {/* Demo Mode Indicator */}
          <div className="p-4 border-t border-white/10">
            <button
              className="w-full flex items-center space-x-3 px-4 py-3 rounded-lg text-left text-gray-400 transition-all glass-button"
              disabled
            >
              <LogOut className="w-5 h-5" />
              <span className="font-medium">Demo Mode</span>
            </button>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="lg:ml-64">
        {/* Mobile Header */}
        <div className="lg:hidden p-4 flex items-center justify-between glass-card">
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="p-2 rounded-lg glass-button text-white"
          >
            {sidebarOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
          <h1 className="text-white font-bold">AdROI | Real-Time AI</h1>
          <div className="w-10"></div>
        </div>

        {/* Desktop Header */}
        <div className="hidden lg:block p-6 border-b border-white/10">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-white">
                {navigation.find(nav => nav.id === activeTab)?.name || 'Dashboard'}
              </h1>
              <p className="text-gray-400">Real-Time Cost-Aware Marketing Platform with Live Tracking</p>
            </div>
            <div className="flex items-center space-x-4">
              <div className="text-right">
                <p className="text-white font-medium">{user.company_name}</p>
                <p className="text-gray-400 text-sm">{user.email}</p>
              </div>
            </div>
          </div>
        </div>

        {/* Page Content */}
        <div className="p-6">
          {activeTab === 'realtime' && <RealTimeDashboard token={token} />}
          {activeTab === 'campaigns' && <CompleteCampaignForm onCampaignCreated={refreshData} token={token} />}
          {activeTab === 'keywords' && <KeywordGenerator token={token} />}
          {activeTab === 'approval' && <CompleteApprovalPanel token={token} />}
          {activeTab === 'simulation' && <SimulationPanel token={token} />}
          {activeTab === 'settings' && (
            <div className="glass-card p-8 text-center">
              <Settings className="w-16 h-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-semibold mb-2 text-white">Real-Time Settings</h3>
              <p className="text-gray-400">Advanced settings available in production version</p>
            </div>
          )}
        </div>
      </div>

      {/* Mobile Sidebar Overlay */}
      {sidebarOpen && (
        <div
          className="fixed inset-0 bg-black/50 z-40 lg:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}
    </div>
  );
};

export default RealTimeApp;
