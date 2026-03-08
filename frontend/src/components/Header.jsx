import React from 'react';
import { TrendingUp, Cpu } from 'lucide-react';
function Header() {
  return (
    <header className="glass-card border-b border-white/10">
      <div className="container mx-auto px-4 py-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <Cpu className="w-8 h-8 text-blue-400" />
              <h1 className="text-3xl font-bold gradient-text">
                AdROI | Cost-Aware AI
              </h1>
            </div>
          </div>
          
          <div className="flex items-center space-x-6">
            <div className="text-sm text-gray-400">
              95% Accuracy Engine Active
            </div>
            <div className="text-sm">
              <span className="text-gray-400">Author:</span>
              <span className="ml-2 font-semibold">Sathish B</span>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
export default Header;
