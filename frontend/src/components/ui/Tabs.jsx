import React, { createContext, useContext, useState } from 'react';
const TabsContext = createContext();
export function Tabs({ children, value, onValueChange }) {
  return (
    <TabsContext.Provider value={{ value, onValueChange }}>
      <div>{children}</div>
    </TabsContext.Provider>
  );
}
export function TabsList({ children, className = '' }) {
  return (
    <div className={`flex space-x-1 ${className}`}>
      {children}
    </div>
  );
}
export function TabsTrigger({ children, value }) {
  const { value: activeValue, onValueChange } = useContext(TabsContext);
  const isActive = activeValue === value;
  
  return (
    <button
      onClick={() => onValueChange(value)}
      className={`px-4 py-2 rounded-lg transition-all ${
        isActive 
          ? 'bg-white/20 text-white' 
          : 'text-gray-400 hover:text-white hover:bg-white/10'
      }`}
    >
      {children}
    </button>
  );
}
export function TabsContent({ children, value }) {
  const { value: activeValue } = useContext(TabsContext);
  
  if (activeValue !== value) return null;
  
  return <div>{children}</div>;
}
