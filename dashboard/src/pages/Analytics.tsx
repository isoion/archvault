import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/Card';
import CostTracker from '../components/CostTracker';
import PerformanceChart from '../components/PerformanceChart';

export default function Analytics() {
  return (
    <div className="p-8 space-y-8">
      <h1 className="text-3xl font-bold">Analytics & ROI</h1>
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 space-y-8">
          <Card className="bg-gray-900 border-gray-800">
            <CardHeader>
              <CardTitle>Channel Growth</CardTitle>
            </CardHeader>
            <CardContent>
              <PerformanceChart />
            </CardContent>
          </Card>
          
          <Card className="bg-gray-900 border-gray-800">
            <CardHeader>
              <CardTitle>Top Performing Content</CardTitle>
            </CardHeader>
            <CardContent>
              <table className="w-full text-sm text-left">
                <thead className="text-xs text-gray-400 uppercase bg-gray-950/50">
                  <tr>
                    <th className="px-4 py-3 rounded-tl-md">Title</th>
                    <th className="px-4 py-3">Views</th>
                    <th className="px-4 py-3">CTR</th>
                    <th className="px-4 py-3 rounded-tr-md">ROI</th>
                  </tr>
                </thead>
                <tbody>
                  <tr className="border-b border-gray-800">
                    <td className="px-4 py-3 font-medium">History of AI</td>
                    <td className="px-4 py-3">15,000</td>
                    <td className="px-4 py-3">4.2%</td>
                    <td className="px-4 py-3 text-emerald-500">+350%</td>
                  </tr>
                </tbody>
              </table>
            </CardContent>
          </Card>
        </div>
        
        <div>
          <CostTracker />
        </div>
      </div>
    </div>
  );
}
