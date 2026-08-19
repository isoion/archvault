import React from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import { Card, CardContent, CardHeader, CardTitle } from './ui/Card';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts';
import { DollarSign, TrendingUp, CreditCard } from 'lucide-react';

const MOCK_COST_BREAKDOWN = [
  { name: 'Gemini', value: 45.50, color: '#3B82F6' },
  { name: 'ElevenLabs', value: 25.20, color: '#10B981' },
  { name: 'Veo', value: 65.00, color: '#8B5CF6' },
  { name: 'Other', value: 14.55, color: '#F59E0B' },
];

export default function CostTracker() {
  const { costData } = useDashboardStore();

  return (
    <Card className="bg-gray-900 border-gray-800 h-full">
      <CardHeader>
        <CardTitle>Cost Analysis</CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        <div className="grid grid-cols-2 gap-4">
          <div className="bg-gray-950 p-4 rounded-lg border border-gray-800">
            <div className="flex items-center space-x-2 text-gray-400 mb-2">
              <DollarSign className="w-4 h-4" />
              <span className="text-xs font-medium">Monthly Total</span>
            </div>
            <div className="text-2xl font-bold">${costData.monthly.toFixed(2)}</div>
          </div>
          <div className="bg-gray-950 p-4 rounded-lg border border-gray-800">
            <div className="flex items-center space-x-2 text-gray-400 mb-2">
              <TrendingUp className="w-4 h-4" />
              <span className="text-xs font-medium">Avg per Episode</span>
            </div>
            <div className="text-2xl font-bold">${costData.perEpisode.toFixed(2)}</div>
          </div>
        </div>

        <div className="h-[200px] relative">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={MOCK_COST_BREAKDOWN}
                cx="50%"
                cy="50%"
                innerRadius={60}
                outerRadius={80}
                paddingAngle={5}
                dataKey="value"
              >
                {MOCK_COST_BREAKDOWN.map((entry, index) => (
                  <Cell key={\`cell-\${index}\`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip 
                formatter={(value: number) => \`$\${value.toFixed(2)}\`}
                contentStyle={{ backgroundColor: '#111827', border: '1px solid #374151', borderRadius: '0.5rem' }}
                itemStyle={{ color: '#F9FAFB' }}
              />
            </PieChart>
          </ResponsiveContainer>
          <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
            <span className="text-xs text-gray-400">Total API Cost</span>
            <span className="font-bold">
              ${MOCK_COST_BREAKDOWN.reduce((sum, item) => sum + item.value, 0).toFixed(2)}
            </span>
          </div>
        </div>

        <div className="space-y-3">
          {MOCK_COST_BREAKDOWN.map(item => (
            <div key={item.name} className="flex items-center justify-between">
              <div className="flex items-center space-x-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: item.color }} />
                <span className="text-sm">{item.name}</span>
              </div>
              <span className="text-sm font-medium">${item.value.toFixed(2)}</span>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
